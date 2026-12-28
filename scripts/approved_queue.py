"""Refresh approved evidence without modifying the catalog or importing new decisions."""
from collections import Counter
from datetime import date, timedelta
import json
import os
import signal
from contextlib import contextmanager
from pathlib import Path

from scripts.literature_pipeline.analysis import fetch_evidence, review
from scripts.literature_pipeline.cli import stable_json, write_atomic
from scripts.publish_catalog import same_record
from scripts.screening_policy import current_human_decision, content_version
from scripts.venue_policy import assess_venue, load_policy

LABELS = {
    'venue': '渠道待核', 'identity': '版本关联待核', 'changed': '证据版本变化，需复核',
    'no_route': '暂无开放全文入口', 'access': '全文访问或解析失败',
    'model': '模型调用或输出待重试', 'quote': '原文引文待核',
    'hold': '全文判断待核', 'ready': '全文核验通过，待显式发布',
    'queued': '等待补核', 'fetched': '已取得全文，待精读',
}


class ProbeTimeout(Exception):
    pass


@contextmanager
def deadline(seconds):
    """On the Linux worker, also bound slow streaming responses and retries."""
    def expired(*_):
        raise ProbeTimeout()
    if not hasattr(signal, 'SIGALRM'):
        yield
        return
    handler = signal.signal(signal.SIGALRM, expired)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, handler)


def probe(paper):
    try:
        with deadline(75):
            evidence = fetch_evidence(paper, timeout=15, extended=True)
    except ProbeTimeout:
        return 'access', ['timeout']
    if evidence['level'] != 'full_text':
        errors = sorted(set(evidence.get('errors', [])))
        return ('access' if evidence.get('routes') or errors else 'no_route'), errors
    if not os.getenv('LITERATURE_LLM_ENDPOINT') or not os.getenv('LITERATURE_LLM_MODEL'):
        return 'fetched', []
    try:
        with deadline(120):
            result = review(paper, evidence, os.environ['LITERATURE_LLM_ENDPOINT'],
                            os.environ['LITERATURE_LLM_MODEL'], os.getenv('LITERATURE_LLM_API_KEY', ''))
    except ValueError as exc:
        return ('quote' if 'unverifiable evidence' in str(exc) else 'model'), ['ValueError']
    return ('ready' if result['decision'] == 'suggest_include' else 'hold'), []


def refresh(root, day, budget=0):
    root = Path(root)
    data = root / 'data'
    state = json.loads((data / 'literature-state.json').read_text())
    ledger = json.loads((data / 'curation-decisions.json').read_text())
    catalog = json.loads((data / 'catalog.json').read_text())
    analyses = {pid: fp for pid, fp, _ in state['analyses']}
    path = data / 'approved-pending.json'
    previous = json.loads(path.read_text()) if path.exists() else {}
    queue = {}
    policy = load_policy()
    papers = sorted(state['papers'], key=lambda p: (previous.get(p['id'], {}).get('next_check', ''), p['id']))
    for paper in papers:
        pid = paper['id']
        approval = current_human_decision(paper, ledger)
        if paper.get('seeded') or approval.get('decision') != 'approve' or any(same_record(paper, r) for r in catalog):
            continue
        fp = approval.get('fingerprint')
        entry = previous.get(pid, {})
        if entry.get('fingerprint') != fp or not entry:
            entry = dict(attempts=0, status='queued', fingerprint=fp, content_version=content_version(paper))
        queue[pid] = entry
        entry['title'] = paper['title']
        blocked = None
        if not fp or fp != analyses.get(pid):
            blocked = 'changed'
        elif paper.get('publication_tracking', {}).get('status') == 'needs_identity_review':
            blocked = 'identity'
        elif (assess_venue(paper, policy)['status'] not in {'eligible', 'preprint'}
              or paper.get('conference_status') in {'accepted', 'accepted-main'}):
            blocked = 'venue'
        if blocked:
            entry.update(status=blocked, next_check=day)
            continue
        if entry['status'] in {'changed', 'identity', 'venue'}:
            entry.update(status='queued', next_check=day)
        if budget <= 0 or entry.get('next_check', '') > day:
            continue
        budget -= 1
        try:
            status, errors = probe(paper)
        except ProbeTimeout:
            status, errors = 'model', ['timeout']
        except (OSError, RuntimeError, ValueError, KeyError, TypeError, IndexError) as exc:
            status, errors = 'model', [type(exc).__name__]
        # A manual midweek run should not skip the coming Sunday.
        delay = 28 if status == 'ready' else ((6 - date.fromisoformat(day).weekday()) % 7 or 7)
        entry.update(status=status, errors=errors, last_attempt=day, attempts=entry['attempts']+1,
                     next_check=(date.fromisoformat(day)+timedelta(days=delay)).isoformat())
        write_atomic(path, stable_json({**previous, **queue}))
        print(pid, status, flush=True)
    write_atomic(path, stable_json(queue))
    counts = Counter(item['status'] for item in queue.values())
    lines = ['# 已批准论文补核', '', f'共 {len(queue)} 篇。仅核验，未自动发布。', '']
    for status, label in LABELS.items():
        if counts[status]:
            lines += [f'## {label}（{counts[status]}）', '']
            for pid, item in sorted(queue.items()):
                if item['status'] == status:
                    detail = ' · ' + ', '.join(item['errors']) if item.get('errors') else ''
                    lines.append(f"- `{pid}` {item['title']} · 已尝试 {item['attempts']} 次{detail}")
            lines.append('')
    stale = [p for p in papers if ledger.get(p['id'], {}).get('decision') == 'approve'
             and not current_human_decision(p, ledger) and not p.get('seeded')
             and not any(same_record(p, r) for r in catalog)]
    if stale:
        lines += ['## 旧批准已失效，需重新审核（不计入补核队列）', '']
        lines.extend(f"- `{p['id']}` {p['title']}" for p in stale)
    write_atomic(root / 'reports/approved-pending.md', '\n'.join(lines).rstrip()+'\n')
    return queue


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--budget', type=int, default=25)
    args = parser.parse_args()
    refresh(args.root, date.today().isoformat(), args.budget)
