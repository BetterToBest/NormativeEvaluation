# NEEC Project Handoff 87

**Next session (88): S42, the Paper v2.0 disclosures (Opus 5.5 at high), when the owner lifts the CCO/OEIAS hold; v2.1 with OEIAS after it.** Reason: judgment prose. Until then nothing in the plan outside CCO and OEIAS remains, except the owner's review of the Report drafts.

## 1. What changed (Session 87, stacked on Session 86's pull request)
- **S43, landing.** I13 fixed by generator: `pass_common.load()` now runs the Session 48 to 50 modules' own `main()` once, silently, so their units carry the computed figures wherever they are read (`fill_template_fields`); it stops with an error if any field is left. `evidence/nsd.md` and Report Part I's generated scorecards regenerated; Part I's note on the defect rewritten as a correction. No status or score changed.
- **The site's notice** (`site/config.json`, `provisional_note`) was reworded, not removed: the Paper v2.0 is not yet written and the Report is a draft, so "not yet written" was still partly true. It now says the scores are frozen at `s84`, the Report is in draft, the Paper is not written, and points to Limits and Contribute. Remove it when S42 and the owner's review are done. `docs/` rebuilt.
- **S49, the PDF.** A draft PDF of the Report (front matter, Part II, Part I; 169 pages) was built from the three Markdown files (pandoc to HTML, headless Chromium) and given to the owner as `NEEC_Report_v2_0_DRAFT.pdf`. It is not committed (3 MB; the repository keeps sources). Rebuild when the drafts are approved.
- 148 of 148 checks pass; captures regenerated.

## 2. Decisions
87.1 (optional, tooling): the fill is in `pass_common.load()`, not in each script, so the old records' captured outputs are unchanged. 87.2 (record): the notice reworded, not removed (see above). 87.3 (record): the PDF is a draft and not committed.

## 3. Next session: start here
`python3 run_all_checks.py > /tmp/out.txt; cmp /tmp/out.txt run_all_checks_output.txt`; then S42 per ledger and `NEEC_OwnerItems_s84.md` sections 1 and 5, once the owner has said the CCO material is open again.
