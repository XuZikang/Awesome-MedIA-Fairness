"""Run the approved literature pipeline in a private macOS checkout."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import plistlib
import shutil
import sqlite3
import subprocess
import sys
import urllib.request

LABEL = 'org.mediafairness.weekly'
HOME = Path.home()
BASE = HOME / '.local/share/medical-fairness-literature'
REPO = BASE / 'repo'
PLIST = HOME / 'Library/LaunchAgents' / (LABEL + '.plist')
GITHUB = 'https://github.com/XuZikang/Awesome-MedIA-Fairness.git'
os.umask(0o077)
os.environ.update(PATH='/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin',
                  GIT_TERMINAL_PROMPT='0', GH_PROMPT_DISABLED='1',
                  LITERATURE_LLM_ENDPOINT='http://127.0.0.1:3425/v1/chat/completions',
                  LITERATURE_LLM_MODEL='qoder-cn/dfmodel',
                  LITERATURE_LLM_CACHE_NAMESPACE='qoder-cn-medical-fairness',
                  PYTHONUNBUFFERED='1')


def git(*args, check=True):
    return subprocess.run(['git', *args], cwd=REPO, check=check)


def install(source, cache):
    """One-time setup. Never overwrite an existing working database."""
    BASE.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not REPO.exists():
        subprocess.run(['git', 'clone', '--bare', '--no-local', str(source), str(BASE/'outbox.git')], check=True)
        subprocess.run(['git', 'clone', str(BASE/'outbox.git'), str(REPO)], check=True)
        git('remote', 'add', 'github', GITHUB)
    private = REPO/'.local'
    private.mkdir(mode=0o700, exist_ok=True)
    database = private/'literature.sqlite3'
    if not database.exists():
        with sqlite3.connect(cache.as_uri()+'?mode=ro', uri=True) as src, sqlite3.connect(database) as dst:
            src.backup(dst)
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    job = dict(Label=LABEL, ProgramArguments=['/usr/bin/caffeinate', '-i', '/usr/bin/python3',
                                              str(REPO/'deploy/macos.py'), 'weekly'],
               StartCalendarInterval=dict(Weekday=0, Hour=10, Minute=7),
               WorkingDirectory=str(REPO), StandardOutPath=str(BASE/'weekly.log'),
               StandardErrorPath=str(BASE/'weekly.log'), ProcessType='Background')
    PLIST.write_bytes(plistlib.dumps(job))
    print(PLIST)


def check():
    for tool in ['git', 'python3', 'pdftotext']:
        if not shutil.which(tool):
            raise RuntimeError('Missing executable: '+tool)
    with sqlite3.connect('file:.local/literature.sqlite3?mode=ro', uri=True) as db:
        if db.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
            raise RuntimeError('Local literature database failed integrity check')
        print('Cached papers:', db.execute('SELECT COUNT(*) FROM papers').fetchone()[0])
    with urllib.request.urlopen('http://127.0.0.1:3425/v1/models', timeout=10) as response:
        if os.environ['LITERATURE_LLM_MODEL'] not in {m['id'] for m in json.load(response)['data']}:
            raise RuntimeError('Configured local Qoder model unavailable')
    subprocess.run(['python3', 'scripts/validate_catalog.py'], check=True)
    print('Local dependencies and model route ready')


def run(mode, packet):
    # origin points to a local bare repository. A GitHub outage cannot lose a batch.
    if subprocess.check_output(['git','status','--porcelain'], cwd=REPO):
        raise RuntimeError('Private checkout contains edits. Review them before continuing.')
    git('fetch', 'origin', 'main')
    git('merge', '--ff-only', 'origin/main')
    if git('fetch', 'github', 'main', check=False).returncode:
        if mode != 'weekly':
            raise RuntimeError('Cannot reconcile approvals without current GitHub state')
        print('GitHub unreachable. Continue discovery locally only.')
        online = False
    else:
        online = True
        git('merge', '--ff-only', 'github/main')
        git('push', 'origin', 'HEAD:refs/heads/main')
    status = 0
    if mode != 'sync':
        check()
        args = ['bash', 'scripts/run_weekly_literature.sh'] if mode == 'weekly' else [
            'bash', 'scripts/run_approved_literature.sh', str(packet)]
        status = subprocess.run(args).returncode
        if status not in (0, 2):
            return status
        git('fetch', 'origin', 'main')
        git('merge', '--ff-only', 'origin/main')
    if online:
        if subprocess.check_output(['git','rev-parse','HEAD']) == subprocess.check_output(['git','rev-parse','github/main']):
            return status
        result = git('-c', 'credential.helper=!gh auth git-credential', 'push', 'github',
                     'HEAD:refs/heads/main', check=False)
        if result.returncode:
            print('GitHub publication pending. Run deploy/macos.py sync after sign-in.')
            return 3
    return status if online else 3


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['install','check','weekly','approve','sync'])
    parser.add_argument('file', type=Path, nargs='?')
    args = parser.parse_args()
    packet = args.file.resolve() if args.file else None
    if args.mode in ('install', 'approve') and (not packet or not packet.is_file()):
        parser.error('Supply a SQLite cache for install or a human-reviewed Markdown file for approve')
    if args.mode == 'install':
        install(Path(__file__).resolve().parents[1], packet)
        return 0
    os.chdir(REPO)
    with (BASE/'job.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.mode == 'check' or (args.mode == 'weekly' and (BASE/'check-once').exists()):
            (BASE/'check-once').unlink(missing_ok=True)
            check()
            return 0
        return run(args.mode, packet)


if __name__ == '__main__':
    sys.exit(main())
