# Automated literature discovery and catalog updates

The weekly pipeline searches arXiv, Europe PMC, PubMed, medRxiv and configured official conference lists, deduplicates identifiers and titles, and uses the existing Qoder DeepSeek endpoint for both screening and editorial review. **Weekly runs publish candidates and Chinese review packets only. New papers enter `README.md` only after explicit maintainer approval.** Chinese reasoning, exact evidence spans and run diagnostics remain in `reports/` on the same branch. The historical `literature-data` branch is retained as an archive and receives no new production updates.

## Catalog and methodology

`data/catalog.json` is the authoritative, public catalog. Each record preserves the original title, primary paper/resource links and available publication-date precision. The renderer `python3 -m scripts.render_catalog` is deterministic and requires no network, private cache or model. It produces colored local SVG badges in two rows below each title, with one badge per Domain/Focus/Stage/Attributes value and no field-name prefixes; the README omits Assets and Evidence display and duplicate plain-text values in the taxonomy table. It produces one complete entry per paper; surveys are integrated and marked with a Survey badge.

The methodology follows Xu et al. (2024): Fairness Evaluation, and Unfairness Mitigation through Pre-processing, In-processing or Post-processing. A separate Stage pending container avoids guessing an unknown mitigation stage. One primary placement reflects the paper's main contribution, while secondary contributions remain in metadata and three English TLDR sentences. Within each category, dates descend from newest to oldest; the latest catalog year has month subheadings. Missing month information is shown as unverified, never replaced by discovery time.

Historical labels and metadata are evidence-limited. Primary abstract/metadata retrieval does not imply a full-methods audit. The original inventory and source audit remain available in `docs/`; per-entry provenance markers are omitted from the README. Chinese classification rationales for the migration are in `reports/catalog-review.md`.

## Screening and human-approved inclusion

**Stage 1: discover, screen and verify venues.** The weekly job reads titles and abstracts with Qoder. It assesses the medical task, algorithm, fairness question, group or individual fairness definition, and evaluation. A positive initial result is a recommendation for human review. Verified CAS 1/2 journals and CCF A/B main proceedings are eligible. A plain preprint is identified as such and can be reviewed. Channel or evidence uncertainty stays in `reports/screening-pending.md`. Machine and venue exclusions go to `reports/screening-exclusions.md` for spot checks. The concise, methodology-first queue is `reports/review-latest.md`.

**Stage 2: apply explicit decisions and prepare publication.** Pass the reviewed Markdown packet to `scripts.publish_catalog`. The command saves approvals, holds and rejections in the durable ledger. Only approvals with a matching evidence version proceed to primary full text. Qoder checks the fairness evidence again, assigns one main methodology and writes the three-sentence English TLDR. It proposes code links from the paper and the pipeline checks that a linked GitHub repository is public and tied to the study. The resulting audit states whether public code was verified in the evidence checked. Full-text, channel or code verification failures retain the approval and leave the record pending. The final catalog is validated before any push.

Queries, overlap, per-query caps and the default 100-analysis budget are in `config/literature.json`. Failed query windows are retained and retried rather than marked complete. Failed English annotations are not promoted and cause a nonzero run status; other completed results are preserved. Full article bodies and abstracts stay out of public state.

## Production deployment

The independent IAI-61 systemd timer runs **Sunday 10:07 Asia/Shanghai** (02:07 UTC), with catch-up after downtime. Source checkout: `~/.local/share/medical-fairness-literature/repo`. Model environment: `~/.config/medical-fairness-literature.env`, mode 600. The existing Magpie user service exposes `http://127.0.0.1:3425/v1/chat/completions`, model `qoder-cn/dfmodel`, provider namespace `qoder-cn-medical-fairness`. Existing Qoder and GitHub credentials remain on the server.

The wrapper locks concurrent invocations, runs tests and catalog validation, and creates a temporary worktree from current `origin/main`. It searches/reviews against the persistent private SQLite database and writes public candidate state and Chinese review reports in that worktree. The wrapper verifies that README, catalog and badges have not changed and stages only candidate state and reports. It validates the completed output, creates a commit and pushes normally to `main`. It uses no force push. A concurrent remote change rejects the push and preserves the unpublished worktree for inspection; the next run starts from updated main. Successfully published worktrees are removed. Fatal runs without a fresh status marker cannot publish stale results.

```bash
systemctl --user status fairness-weekly.timer
systemctl --user start fairness-weekly.service
journalctl --user -u fairness-weekly.service -n 80 --no-pager
```

The GitHub workflow supports manual dispatch with an externally reachable model endpoint. Production uses the server's existing local sign-in. No extra weekly Codex automation or hosted schedule is required.

## Local operation

Python 3.9+, standard library only:

```bash
# Discovery and Chinese reports only; no model calls
python3 -m scripts.literature_pipeline.cli --metadata-only

# Model screening and Chinese human-review packets
python3 -m scripts.literature_pipeline.cli --require-model

# Explicit application after the maintainer submits approvals
python3 -m scripts.publish_catalog --approval-file /path/to/reviewed.md

# On the Linux deployment checkout, with its existing model environment loaded:
# Validate, commit and push reviewed changes from an isolated worktree.
bash scripts/run_approved_literature.sh /path/to/reviewed.md

# Deterministic render and validation
python3 -m scripts.render_catalog
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -q
```

Set `LITERATURE_LLM_ENDPOINT`, `LITERATURE_LLM_MODEL`, optional `LITERATURE_LLM_API_KEY`, and a stable `LITERATURE_LLM_CACHE_NAMESPACE` in the local environment. `--require-model` refuses missing configuration or a zero analysis budget. HTTPS is required outside loopback. Article text is sent to the configured model provider. Official open-access XML/HTML and PDFs are used. PDF reading requires `pdftotext` (Poppler).

Public files: `data/catalog.json`, `data/literature-state.json`, `reports/latest.md`, `reports/weekly.md`, `reports/catalog-proposals.md`, `reports/catalog-screening.md`, and `reports/run-status.json`. Private `.local/literature.sqlite3` retains fetched abstracts and review caches. Public JSON restores an empty database; copy private SQLite separately for full local continuity. Never run simultaneous processes against the same database.

## Maintainer review

See [the Chinese review guide](review-workflow.md). Open `reports/review-latest.md`; reply in chat with stable paper IDs and approve/reject/hold decisions, or edit the decision and comment lines in the Markdown file and provide it to the assistant. The weekly job never passes an approval file. Default pending and model suggestions are not approval.

## Screening priority and review scope

The [maintainer screening policy](screening-policy.md) prioritizes original methodology and empirical fairness audits. Reviews/commentaries are down-ranked and need both a specific medical disease/task and substantive detailed fairness analysis, each supported by source evidence. Incidental mentions are excluded from recommendations. The policy version invalidates machine caches without erasing stable human decisions. A human can request full-text assessment of an excluded paper. Final publication requires sufficient full-text evidence and the applicable venue gate. Unchanged rejected papers are skipped in model review and future review packets.

## Methodology search lanes

`config/literature.json` contains nine primary query families for mitigation, evaluation/benchmarks and bias mechanisms across arXiv, Europe PMC and PubMed. Queries explicitly combine medical context, algorithmic content and a central fairness subject; publication-type and title exclusions reduce review-heavy results. Two separate supplementary review queries search fairness-centered reviews. Article-type metadata further lowers review priority. New query text creates new query IDs and performs the configured initial lookback before advancing independent watermarks; identical records still deduplicate against the existing database and human decisions.

Domain values distinguish imaging modalities, and may contain multiple values for studies that use multiple inputs. The model prompt, cache version, issue form and README validator share the modality vocabulary. Historical machine analyses retain their original schema as audit evidence; stale schema versions are not reused for new model analyses. Human decisions remain tied to article content, so changing display labels does not erase approval or rejection.

## medRxiv and conference discovery

medRxiv uses its official paginated date feed, with a broad medical-fairness keyword filter before the model receives the candidate. Conference discovery starts with the MICCAI 2026 open-access list, EMNLP 2026 main proceedings in the ACL Anthology and the NeurIPS 2026 official downloads list. The configured dates determine when each list is checked. MICCAI and NeurIPS detail pages enrich title matches. EMNLP embeds abstracts, while papers without a verified regular-paper format remain pending. A conference list establishes the stated publication or acceptance status, and a program listing or workshop alone does not establish a CCF main-conference publication. Refresh the configured editions as organizers release new lists. Each source and list retains its own completion and retry window.

## Recall and publication identity safeguards

The weekly wrapper runs the approved-paper recall regression before discovery. Six generated recall queries supplement the nine methodology and two review queries, using independent watermarks and persistent discovery-lane provenance. Bounded arXiv/Crossref checks preserve preprint/formal identity links and flag ambiguous matches. They never promote a paper or rewrite the main catalog automatically. See [recall and version tracking](recall-and-publication-tracking.md).

New formal publications must satisfy the evidence-backed [venue policy](venue-policy.md): CAS major zones 1/2 for journals or CCF A/B main conferences. Unverified ranks stay pending. A frozen list preserves the 139 already approved catalog records without claiming they satisfy the new thresholds. Human approval and current source evidence remain necessary; the publication entry point and catalog renderer also enforce the prospective venue gate.

## Incremental retrieval and approval recovery (2026-12-28)

The weekly job retains its Sunday 10:07 Asia/Shanghai timer. It reads through the previous UTC day. Existing queries resume from the last completed retrieval minus 14 days. New arXiv queries start with 30 days. Four short revision queries scan in descending last-update order, independent of submission queries. The updated-date scan stops below the lower bound, at the end of results, or at the configured cap. A cap before the lower bound leaves the query incomplete. The total for a revision query describes the full matching feed, not the interval. Check `scanned` and `records` separately.

bioRxiv and medRxiv share pagination checks. A changed total, repeated record, early empty page or interrupted later page retains validated records and leaves the checkpoint open. Each source reports scanned and topic-filtered counts separately. After a failed Git push the local runner checks the pending commit before searching again. Diverged history requires manual reconciliation. No force push is used.

The configured conference editions now include [MIDL 2026](https://proceedings.mlr.press/v315/), [CHIL 2026](https://proceedings.mlr.press/v333/) and [ACL 2026 long papers](https://aclanthology.org/volumes/2026.acl-long/). The extended windows allow backfill. PMLR matches begin with titles, followed by detail requests. ACL matches include available abstracts. The generated `reports/conference-coverage.md` distinguishes inactive windows and missing sources from confirmed scans. Check the upcoming year from November onward. The venue gate remains independent of discovery.

### Approved papers

The weekly runner calls `python3 -m scripts.approved_queue --root PATH` after discovery. It rechecks up to 25 due records in `data/approved-pending.json`. Use `--budget 0` for an offline refresh. The [queue report](../reports/approved-pending.md) separates missing routes, access or extraction errors, citation validation, channel eligibility and readiness. Only the explicit publication command imports approvals and edits the catalog. A ready result still needs editorial checks, code verification and validation. Changed content needs a new decision. Weekly checks never submit an approval packet.

The worker looks for `.local/pdfs/PAPER_ID.pdf` or a private directory set by `LITERATURE_PDF_DIR`. Supply only documents permitted for processing by the configured review model. The local file stays out of Git. As with public evidence, extracted text is sent to the configured model. PDF extraction requires Poppler. The title must match the extracted first pages. Other routes include PMC ID conversion, Europe PMC open XML, DOI-linked OpenAlex locations, Research Square and Preprints.org, plus Unpaywall when `UNPAYWALL_EMAIL` or `NCBI_EMAIL` is configured. Optional `OPENALEX_API_KEY` stays in the service environment. Publisher and repository PDFs use restricted HTTPS hosts. A failed lookup never implies that no published version exists.

### Publication reconciliation

Up to 60 due identities are checked per run. Pending approvals lead, followed by publication leads and recommendations, catalog preprints and routine checks. One fifth of the budget is reserved for the oldest remaining records. The [promotion report](../reports/promotion-review.md) is generated with `python3 -m scripts.promotions`. It lists unique confirmed relations passing the formal venue policy. Unconfirmed title matches and conflicting identities remain in publication tracking.

After explicit approval of a pair, verify the new version still supports the existing method and TLDR. In an isolated checkout run `python3 -m scripts.promotions --approved-pair PAPER_ID FORMAL_DOI`. The original link and identity are preserved. Review the diff, run the unit tests and catalog validator, then publish the reviewed change. If content has changed, perform a new full-text review before promotion.
