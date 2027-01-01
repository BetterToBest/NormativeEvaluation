# NEEC Project Handoff 88

**Next session (89): apply the owner's review of the drafts, and C3.2 once the held-rent study is in (Opus 5.5 at high; Sonnet 5.5 if only mechanical), then S49, the final PDFs.** Reason: version 2.0 waits only on the owner.

## 1. What changed (Session 88, 2027-01-01)
- **The hold is lifted.** The owner opened CCO and OEIAS work again, leaving out figures from Hub papers not yet reviewed and noting that one more simulation study (held prices, with rent) is being set up.
- **S42: Paper v2.0 drafted** (`NEEC_Paper_v2_0.md`, about 6,000 words): a new, self-contained paper, not an edit of v1.4. The conflict of interest comes before the introduction; section 8 gives the standing with and without each owner decision. Its tables are written by `build_paper_v2.py` and checked by the harness with the counts the prose quotes. Sections 3 and 4 keep v1.4's numbering and words for the premises and core criteria. v1.4's further statistics on the premises were not rechecked and are not repeated.
- **Report Part II corrected.** Every count in Part I's prose was compared with the scorecards: all hold. In Part II, which was quoted by hand, five statements were wrong or incomplete: Status Quo is above one Partially Adequate entry, not four; the top eleven entries lie within 2.5 points, not only the top eight; on the readings alone the CCO entry is level with Ostrom-Style Commons Governance as well as Integral; the three-way tie also holds when C1.4 and C4.2 are tripled; and its first place rests on 58.1 and 79.1 to 79.3, since 79.4 raised other entries.
- **Found: C3.2's clause 2 has lost its source** (`STATE.md`, top). Other withdrawn Hub figures cited for the CCO entry (0.95% a year in C3.2 clause 1; the sensitivity results in C3.4 clause 1) are not needed by the clause they support: the simulation at full backing and the scorer's own adjustment run carry them.
- **Public pages moved to v2.** `build_readme.py` reads `neec_scores_v2.csv`; `llms.txt` and `CITATION.cff` say 29 criteria; the site's Limits page states the two standings, the C3.2 issue and a corrected sentence on close calls (two are enough for a tie); the tier-band question's effect is filled in (none on 29).
- `run_all_checks.py` runs its checks in parallel, with the same output: 149 of 149 pass.

## 2. Decisions
88.1 (record): hold lifted by the owner. 88.2 (optional): Paper v2.0 is a new short paper; v1.4 stays as the record. 88.3 (correction): Part II's five statements. 88.4 (record): C3.2 put to the owner, who asked that the later studies, including the held-rent study about to run, be checked before any figure changes; those since November 15 do not supply the evidence (`STATE.md`, top); the score is unchanged. 88.5 (optional, tooling): `build_paper_v2.py`, harness v54, parallel checks. 88.6 (correction): README, `llms.txt`, `CITATION.cff` and Limits.

## 3. Next session: start here
1. `python3 run_all_checks.py > /tmp/out.txt; cmp /tmp/out.txt run_all_checks_output.txt`.
2. If the held-rent study has reported, read its 8% rows for C3.2 clause 2 and put the choice to the owner (`STATE.md`, top). Change the cell only on the owner's answer.
3. Apply the owner's edits to the Paper and Report; remove the draft notes and the site's `provisional_note`; point `site/config.json` at `NEEC_Paper_v2_0.md`; build the PDFs (S49).
4. Version 2.1 waits on ledger hub S8 (the Hub papers and the release OEIAS is read on).

Did not stop at a limit.
