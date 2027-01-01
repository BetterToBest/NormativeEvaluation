# NEEC state

> **Ledger (Dec 18, 2026):** the project ledger was rebuilt with open work only: https://claude.ai/artifact/WzeHQJWsPmY1yksiwPkvHF, project `neec`. Earlier mentions of ledger F1hceP6XEfPQ1pf6Sw1Ki8 below are history; its export is in BetterToBest/research-update `archive/ledger-2026-12-18/`. NEEC's version 2.0 is finished except for the owner's review; only version 2.1 waits on the Hub hand back.


**Next session (89): apply the owner's review of the Paper and Report drafts, and C3.2 once the held-rent study is in (Opus 5.5 at high if the edits are judgment prose; otherwise Sonnet 5.5), then S49, the final PDFs.**
Reason: version 2.0 waits only on the owner's review. Version 2.1 (OEIAS, then Claude's system) waits on the Hub hand back (ledger hub S8).

**Session 88 (2027-01-01) did S42.** The owner lifted the CCO and OEIAS hold (figures from unreviewed Hub papers stay out). Paper v2.0 drafted (`NEEC_Paper_v2_0.md`, tables by
`build_paper_v2.py`); Part II's hand-quoted figures checked and five corrected; README, `llms.txt`, `CITATION.cff` and the site moved to the v2 scores and drafts. No score changed; 149 checks.

**Waiting on a study, then the owner: CCO-PTF-PTH-SZH-CIP's C3.2, clause 2.** (Owner, 2027-01-01: check the studies since November 15 and the one about to run before adjusting any figure.) Cleared on the framework paper's 3.2% (outside inflation 8%), which the Hub withdrew on 2026-11-15 (research-hub 4ab0821). Nothing
else shows the clause. Studies checked: the held-prices and lagging-pay studies (compassionism-simulation `data/studies/held-means.json`, `lag-means.json`) ran 8% outside inflation; in all 60 design
rows prices rose 8.1% to 8.5% a year over the first 20 years (from `plv_19`), 8.0% without the design. The model passes outside inflation through in full, and held prices cover at most about 7% of a
budget. **Read the held-rent study (being prepared Jan 1, 2027) at 8% first**, especially what households pay after held prices, then put the choice to the owner: 0.5 (total 16.0, first alone by 0.5, first
alone in 26 of 29 drops) or 1.0 kept. Arithmetic only: about 38% of the basket must be held flat for 5% in the first year, about 54% to average 5% over 19 years. Apply by a generator layer after
`owner_s84.py`; then revise the Paper (abstract, conflict section, 7, 8), Part II, README and Limits, which name 16.5.

**Session 87 did S43 and S49:** I13's template fields filled by generator (`pass_common.fill_template_fields`), the site's notice reworded
(not removed; the Paper is unwritten), a draft Report PDF made (not committed).

**Session 86 did S73:** the Report's front matter and Part II (`NEEC_Report_v2_0_Front_Matter.md`, `NEEC_Report_v2_0_Part_II.md`); no score changed.

**Session 85 (2026-12-20) did S44:** the site's Limits page (`limits.html`), stating ledger I12 items 2 and 3 and open items (a) to (e).
No score changed. The outside review's result files survive in `outside_review_r1/results/`.

**What is true now.** Rewritten by every session before its pull request (`CLAUDE.md`); the handoff says what
changed, this file says what holds. Last rewritten by Session 85 (the limits page); before that Session 84 (the owner's items applied, two consistency gaps closed, the entry renamed, Report v2.0 Part I
begun; decisions 84.1 to 84.8) (2026-10-21). It consolidates the standing notes and open items of Handoffs 43 to 58, which no longer
need to be read for them.

## Position

- **Stage 2 of the plan** (the rescoring pass on the v2.0 criteria), complete in Session 65; stage 3 applied (its three files written and published provisionally, decision 66.1). Group 2.1 done (Session 51); Session
  52 built the shared module and the triage; group 2.2, C1.2a re-read as class M, done (Session 53,
  `NEEC_Rescoring_s53.md`): all 23 units read, no entry clears C1.2a, five fall, one rises, no tier changes. **Group
  2.3, C1.3 re-read as class M, done (Session 54, `NEEC_Rescoring_s54.md`)**: the 20 units not yet re-estimated read;
  only Centrally Planned Socialism clears C1.3 (flagged); five designs fall from 1.0 to 0.5; no failure count or tier
  changes. **Group 2.4, C3.5 read as class I, done (Session 56, `NEEC_Rescoring_s56.md`)**, the first class I group:
  four rise from 0.0 to 0.5, Universal Basic Services falls from 0.5 to 0.0; no tier changes. **Group 2.5,
  CCO-PTF-CIP-SZH's nine simulation units re-read on v5.6.0, done (Session 57, `NEEC_Rescoring_s57.md`)**: C3.2 fell from
  1.0 to 0.5 (decision 57.7), which **the owner reversed (decision 58.1, ledger d37): C3.2 is 1.0**, applied as a part of
  the pass of its own, "58.1" (`owner_s58.py`); the other eight hold, and the owner has **paused** S57-3.3 (decision
  58.2, ledger d38). **Group 2.6, C5.2 re-read as class M, done (Session 58, `NEEC_Rescoring_s58.md`)**: the 16 units
  not yet re-estimated read on part (b9)'s precedent test; Integral rises from 0.0 to 0.5 on the design's own white paper
  (v0.1, December 2025), flagged toward 0.0; Sovereign Wealth Fund Statism rises from 0.5 to 1.0 on Norway's and
  Timor-Leste's deployments, flagged toward 0.5; the other 14 hold (Centrally Planned Socialism and Fully Automated
  Luxury Communism at 0.0). **Integral moves from Partially to Potentially Adequate**, the pass's first tier change in
  stage 2's groups. **Group 2.7, C1.4 read as class I, done (Session 60, `NEEC_Rescoring_s60.md`)**, on the cache
Session 59 built: no unit's sources state either clause in any displacement scenario, so none is 1.0; Universal Basic
Income falls from 1.0 to 0.5 (a correction, as parts (b4) and 2.5 read the other 1.0s); 19 hold, five at 0.0; Integral
holds at 0.5 on its white paper, so first place stays shared; no tier changes. **Group 2.8, C4.3 re-read as class M,
done (Session 61, `NEEC_Rescoring_s61.md`)**: the 16 units not yet re-estimated read on the measure v2.0 names, the four
configured economies on their household surveys (cached in `evidence_cache/C4.3/`); no unit shows either clause, so none
is 1.0; Status Quo falls from 0.5 to 0.0 (a correction: on the Census series the gap between Black and Asian households
is above 50% and wider than in 2002, and the Black-white gap has stayed between 35% and 45% since 1972), which also
resolves the 0.0 anchor's inconsistency logged since Handoff 30; 15 hold, three at 0.0 (LM, CN, QA); Singapore's clauses
are short on its 2025 survey (the Malay gap widened) and it holds at 0.5; Integral holds at 0.5 on its white paper, so
first place stays shared; Status Quo gains a failure, no tier changes. **Group 2.9, C3.1 read as class I, done (Session 63,
`NEEC_Rescoring_s63.md`)**, on the cache Session 62 built and ten data files Session 63 added (BEA series through FRED;
the ILO's SDG 1.3.1 through the UN SDG API): no unit clears all three clauses, so none is 1.0; Status Quo rises from 0.0
to 0.5 (a correction: US benefits rose 35.5% in 2020 against a 2.1% fall in real GDP, the CARES Act was signed within a
week of the claims jump, coverage is 78.8%; flagged toward 0.0); 15 hold, Libertarian Minarchism at 0.0; Qatar
(coverage 4.1%) and Doughnut Economics are flagged toward 0.0; no tier changes. **Group 2.10, C4.2 Ecological Compliance re-read as class M, done (Session 64, `NEEC_Rescoring_s64.md`)**,
on two data files Session 64 added to the cache (the Global Carbon Budget's consumption-based accounts and the IUCN Red List
Index, as Our World in Data republishes them): **nothing moves**. All 16 hold, eight at 0.5 and eight at 0.0; no unit clears
all four clauses, so none is 1.0. The four configured economies are short on carbon (the United States cuts
consumption-based emissions 0.7% a year over 2019-2023 against a bar of 3.8%; China and Qatar raise them; Singapore's sign
depends on the window) and on biodiversity; Nordic Social Democracy clears clause 2 (the index unchanged 2015-2025 in
Denmark, Finland, Norway, Sweden), the first C4.2 clause cleared in the pass, and is short on carbon (Denmark and Sweden);
the footprint and boundary clauses are not shown for any unit (the footprint accounts were unreachable). Six flags, two of
which could change a tier (Market Socialism toward 0.0, Sovereign Wealth Fund Statism toward 0.5); no tier or rank changes.
**Session 65 (decision 65.1, the owner's request to finish the pass in one or two sessions) read every remaining unit in play and
scored the 69 new units (`NEEC_Rescoring_s65.md`, `rescoring_s65.py`)**: C4.1, C4.4, C3.4, C4.5, C2.5, C1.1 (128 units not yet
re-estimated across the nine criteria, with C2.1, C2.4 and C2.3 held without re-measuring their indicators, decision 65.2): four rise,
one falls, 123 hold. Status Quo C4.1 and C4.4 0.0 to 0.5 (corrections), Qatar C4.1 0.5 to 1.0 (flagged toward 0.5), Participatory
Economics C4.5 0.0 to 0.5 (flagged toward 0.0), Integral C3.4 1.0 to 0.5 (flagged toward 1.0). On the 26 criteria first place is
shared by CCO-PTF-CIP-SZH and Participatory Economics at 14.5 (Integral 14.0, Nordic Social Democracy 13.5); on the 29, with the 69
new units (no 1.0; China and Centrally Planned Socialism the 0.0s), CCO-PTF-CIP-SZH and Participatory Economics 16.0, Integral
15.5, Nordic Social Democracy 15.0; tiers 7 Potentially, 7 Partially, 9 Structurally Inadequate. **Stage 3 is applied
(`apply_pass_s65.py`: `neec_corpus_v2.json`, `neec_scores_v2.csv`, `summary_blocks_v2.json`), and the site publishes them with a
provisional notice (decision 66.1; the owner confirmed d49, decision 67.1).** The stage 2 pass has no unit left in play.
- **Landing:** by pull request and the owner's merge (W9, decision 52.3). The session opens the pull request; `harness.yml`
  checks it; the owner merges; `land-session.yml` reruns the checks on `main` and tags each `NEEC Session <n>` commit.
- **Criteria:** v2.0, 29 criteria in `criteria.json`; protocol draft.9. Published scores remain on 26 criteria until
  stage 3 applies the pass by generator.
- **Simulation pin (decisions 57.3, 57.5; 52.9's freeze superseded):** `BetterToBest/compassionism-simulation` at
  `d10ed6e` (v5.6.0), `harness.js` md5 `84be3bc9`, `index.html` md5 `2e1cc8c7`; its engine is the v5.6 release's.
  Groups 2.1 to 2.3 read `5a7a7b1` (v4.20) and stand as the pass's history. **Research Hub pin:** `8e8a6ba` (its later
  commits, to `1f7781d` on 2026-10-15, move only the simulation's replication page and README and the wiki index; no
  design paper changed).
- **Standing now (Session 84, ledger S68 and S69 done; decisions 84.1 to 84.8; `NEEC_OwnerItems_s84.md`).** The adjudicated
  state with Session 84's layer laid over it (`owner_s84.py`, `final_pass.settled_state()`, written by `apply_owner_s84.py`):
  the owner's answers applied as the adjudication reads them (D66: Degrowth's and Participatory Economics' C3.4 1.0 to 0.5;
  D67: CCO-PTF-PTH-SZH-CIP's C2.2 and C5.3 1.0 to 0.5), CCO-PTF-PTH-SZH-CIP C3.4's clauses 1 and 3 sourced (the verdict holds
  at 1.0 on decision 79.3), and Participatory Economics' C1.2b 1.0 to 0.5 by the adjudication's rule 4. **CCO-PTF-PTH-SZH-CIP
  16.5 first alone**; Nordic Social Democracy, Market Socialism and Participatory Economics 15.5; Integral, Sovereign Wealth
  Fund Statism and Ostrom 15.0; UBI, Degrowth, Georgism and Islamic Finance 14.0; no tier changes. First under all four
  weighting schemes and every single-criterion drop. **On the readings alone** (the owner's raises 58.1 and 79.1 to 79.4
  reversed) CCO-PTF-PTH-SZH-CIP stands at 14.5, fifth, and Market Socialism, Nordic Social Democracy and Participatory
  Economics share first at 15.5 (the record, section 5, gives every decision singly). **The scores freeze at the `s84` tag**
  (decision 83.13 moved on), except through the push-back route (S72). The Session 83 state is kept as
  `neec_corpus_v2_s83_snapshot.json` and its two companions (`apply_adjudication_s83.py` writes them).
- **The entry's name (decision 84.5, ledger D68, S69 done).** The entry is shown as **CCO-PTF-PTH-SZH-CIP** everywhere the
  current state is generated (corpus `display_name`, CSV, blocks, evidence reports, site and its visual suite), through one
  mapping, `display_names.py`. Its `key` (`CCO-PTF-CIP-SZH`) and code (`CCO`) are identifiers and do not change. **The records
  of Sessions 1 to 83, and the generators that rebuild them, keep the old name CCO-PTF-CIP-SZH**; it names the same entry.
  Quotations of published documents keep their words (the v1 rationales quoted in the evidence reports).
- **Outside review adjudicated (Session 83, ledger S65 done; decisions 83.1 to 83.13; ledger D65, D66, I12; I9 settled).** Every one
  of the 177 disagreements was adjudicated on the sources by one rule (`NEEC_Adjudication_s83.md`, section 2; `adjudicate_s83.py`):
  150 hold NEEC's verdict, 17 adopt the reader's, 1 reaches a third reading, 4 go to the owner, 5 are owner-decided cells that
  stand. **18 verdicts change** (applied by `apply_adjudication_s83.py`; 8 up, 10 down): C1.2b DG, INT, MC 1.0 to 0.5 and FALC 0.0
  to 0.5; C1.5 LM 0.0 to 0.5; C2.2 UBI 1.0 to 0.5; C3.2 SG 1.0 to 0.5; C3.3 DG, PE, INT 1.0 to 0.5 and SQ 0.0 to 0.5; C3.5 CPS
  0.5 to 0.0; C4.5 LM 0.5 to 0.0; C5.1 FALC 0.0 to 0.5; C5.3 UBI 0.5 to 1.0; C5.4 SC 0.0 to 0.5; C5.5 MS, UBI 0.0 to 0.5. Three
  clause revisions (INT C3.2, INT C5.3, SWF C3.4), ten new close calls. **Standing:** CCO-PTF-CIP-SZH 17.5 first alone,
  Participatory Economics 16.5, Nordic Social Democracy and Market Socialism 15.5, Integral, SWF and Ostrom 15.0, Degrowth 14.5;
  no tier changes. **To the owner, not applied:** CCO-PTF-CIP-SZH's C2.2 and C5.3 read 0.5 (held at 1.0 under 69.4; D65);
  Degrowth's and Participatory Economics' C3.4 read 0.5, decision 79.4's condition not shown (kept at 1.0; D66). With all four
  applied CCO-PTF-CIP-SZH 16.5, PE 16.0. `weighting_s83.py`: first place holds under all four schemes and every single-criterion
  drop; it turns only if every close call goes against the leader and for the runner-up. The Session 79 state is kept as
  `neec_corpus_v2_s79_snapshot.json` and its two companions (read by `compare_outside.py` and `outside_kit.py`).
- **Outside review compared (Session 82, ledger S64 done; decisions 82.1 to 82.3, D64).** The run finished 2026-10-20 13:41Z (reader
  696/696, stage B 8/8, Jev 294/294: 189 whole-pack, 105 windowed under D63; the hosts' deviations are in the record). `compare_outside.py`
  (harness, with a negative control; the results are committed as gzip in `outside_review_r1/results/`) applied the pre-registration.
  Verdict agreement 490 of 667 (73.5%); clause agreement 56.1%; calibration lean +0.012; CCO-PTF-CIP-SZH's lean -0.103 (excludes 0, from the
  owner-decided cells); first place under the reader's verdicts: Nordic Social Democracy 18.5 (CCO-PTF-CIP-SZH 14.5). No score changed.
  Adjudicated in Session 83 (bullet above). The owner confirmed D63, D64 and I11 (decisions 83.1 to 83.3).
- **Outside blind review (Sessions 80 and 81, decisions 79.6, 79.8, 80.1 to 80.8, 81.1 to 81.4; ledger S63, S64, D61, D63, I11).**
  Launched by the owner on 2026-10-19 (not by a session: the Claude app could not push there); results in
  `compassionism-sim-results`, `neec-outside-review/r1/` (read there; Session 81 pulled nothing into this repository).
  Kit, runner and pre-registration are as Session 80 built them (kit manifest md5 `7174064e`, runner md5 `7d952ac4`,
  `PREREG.md`). **One change, the owner's (decision 81.1): the reader is called at NVIDIA's own API, not OpenRouter**
  (`integrate.api.nvidia.com/v1`, secret `NVIDIA_API_KEY`), same model `nvidia/nemotron-3-ultra-550b-a55b`;
  `PROVIDER_NOTE.md` there, written before any reader call, says what may differ. State on 2026-10-20 05:09 UTC (run
  39372446024, the third): **reader 696 of 696 answered** (all `ok`; 19 transient errors without an HTTP answer retried
  to `ok`; every served model id is `nvidia/nemotron-3-ultra-550b-a55b`, every finish `stop`); **stage B 8 of 8**; **Jev
  378 of 588 passes**. Reader answers: 849 clauses `short`, 593 `not_shown`, 335 `cleared`, 23 `moot`; 572 of 696 mark
  `closed_book` (the kit has 373 closed-book units, so the field is the reader's own flag, not the kit's mode: Session 82
  must not equate them). No leak sign: no answer names NEEC, the owner or Jev. **Jev rejects 105 of the 294 units**, both
  passes (210 of 588 unit-passes), with HTTP 400 `max_tokens_exceeded` and no usage: every unit of C2.1, C2.4, C2.6, C3.6, C4.2, C4.6 and two C4.4
  units. It is not the pack's length alone (failures start at 60,676 characters; ok requests reach 104,048), and 35
  requests had their pack cut at 200,000 characters. Cause unknown; no key here to test. The workflow keeps retrying them
  every 4 hours at no cost, and no `DONE` is written while any is missing. Harness unchanged (v50, 140 checks). **Superseded on 2026-10-20 13:41Z:** the 105 units were rerun under D63 and `DONE` was written; see the bullet above.
- **Harness:** v53, 147 checks (`apply_owner_s84.py --check` and its negative control, since Session 84;
  `apply_adjudication_s83.py --check` and its negative control, `weighting_s83.py`, since Session 83;
  `compare_outside.py` and its negative control, since Session 82; `outside_kit.py --check` and its negative control, `outside_kit_check.py` and `--negative`,
  `outside_review_runner.py --selftest`, since Session 80; `evidence_cache_s77.py` and `blind_s77.py`, since Session 77; `evidence_cache_s76.py` and `blind_s76.py`, since Session 76; `evidence_cache_s75.py` and `blind_s75.py`, since Session 75; `evidence_cache_s74.py` and `blind_s74.py`, since Session 74; `evidence_cache_s73.py` and `blind_s73.py`, since Session 73; `evidence_cache_s72.py` and `blind_s72.py`, since Session 72; `evidence_cache_s71.py` and `blind_s71.py`, since Session 71; `evidence_cache_s70.py`, since Session 70; `blind_review.py --selftest`, since Session 69;
  build_evidence.py --check and its negative control, since Session 68; rescoring_s65.py, apply_pass_s65.py --check),
  byte-identical in the container (Python 3.13 in Sessions 56 to 64; 3.11 before) and checked by `harness.yml` on 3.12.
- **Site:** live at https://bettertobest.github.io/NormativeEvaluation/, v2.0 scores published with a provisional notice (decision 66.1; `site/config.json` `scores.publish` true,
  `scores.provisional_note`); the Session 66 pull request is merged. Each system page links its evidence report (decision 68.2). Remove the note when Report and Paper v2.0 are released.
- **Evidence reports (Session 68, decisions 68.1 to 68.3):** `evidence/` holds one report per system (`<code>.md`, 23) and `index.md`, generated by
  `build_evidence.py` from the pass, the v2 corpus, scores and blocks, `criteria.json` and the scoring documents: for each of the 29 criteria the
  score, each clause's status, reading and source with the `evidence_cache/` files linked, the close call, the pass's note, and links by line to the
  pass record and the published (v1) rationale (quoted). 667 sections: 427 re-read, 69 new in v2.0, 171 held (no unit reads them; the published
  rationale is shown). Never edited by hand (check 113).
- **Standing after Session 79** (superseded by Sessions 83 and 84 above; published provisionally then, `NEEC_OwnerDecisions_s79.md`, section 3). The
  Session 78 state with the owner's decisions 79.1 to 79.4 laid over it (`final_pass.owner_state()`, `apply_owner_s79.py`):
  seven cells 0.5 to 1.0, CCO-PTF-CIP-SZH C1.2a, C2.5 and C3.4, and C3.4 for Integral, Participatory Economics, Degrowth
  Economics and Ostrom-Style Commons Governance. **CCO-PTF-CIP-SZH 17.5 alone first**, Participatory Economics 17.0,
  Integral 16.0, Nordic Social Democracy and Degrowth 15.5, Market Socialism, Sovereign Wealth Fund Statism and Ostrom
  Commons 15.0; the rest as below. No tier changes (8, 7, 8). CCO-PTF-CIP-SZH's 17.5 includes 2.0 from four owner
  decisions (58.1, 79.1 to 79.3); on the readings alone it would stand at 15.5. Every revised cell keeps its prior reading
  as a close call (160 close calls in all). The Session 78 files are kept as `*_s78_snapshot.*`.
- **Standing before the owner's decisions of Session 79** (Session 78, ledger S61; `NEEC_FinalApplication_s78.md`, section 3).
  The 23 entries on the 29 criteria after the blind re-read's final readings (Sessions 71 to 77) were applied by
  `apply_final_s78.py`: **Participatory Economics 16.5 alone first**, CCO-PTF-CIP-SZH 16.0 (0 failures), Nordic Social
  Democracy and Integral 15.5, Market Socialism, Degrowth and Sovereign Wealth Fund Statism 15.0, Ostrom Commons 14.5,
  Georgism, Mutual Credit, Singapore and Islamic Finance 14.0, Universal Basic Income 13.5, Universal Basic Services 13.0,
  Status Quo and Modern Monetary Theory 12.5, China 11.5, Stakeholder Capitalism and FALC 11.0, Qatar 10.0, Libertarian
  Minarchism and Doughnut Economics 9.5, Centrally Planned Socialism 7.0. **8 entries Potentially Adequate, 7 Partially, 8
  Structurally Inadequate.** Against the pass's own result (Session 65): 28 verdicts changed (by group: Sessions 71 to 77
  5, 2, 8, 3, 6, 0, 4), and **two tiers**: Sovereign Wealth Fund Statism Partially to Potentially Adequate (3 to 2 failures)
  and Universal Basic Income Structurally to Partially Adequate (7 to 5); Participatory Economics alone first where it shared
  first with CCO-PTF-CIP-SZH at 16.0. No CCO-PTF-CIP-SZH verdict changed (nothing for the owner under decisions 57.2 and
  69.4). After the pass alone (Session 65) the standing was CCO-PTF-CIP-SZH and Participatory Economics sharing first at
  16.0 on the 29, 7 Potentially, 7 Partially and 9 Structurally Inadequate (`NEEC_Rescoring_s65.md`); the per-group
  consequences as each blind session computed them are in `NEEC_BlindReview_s71.md` to `s77.md`, section 7 or 8.
- **Stage 3b inserted, before stage 4 (decisions 69.1, 69.2; ledger D52 to D54).** Sessions 63 to 65 ran on Sonnet 5.5, not
  the Opus 5.5 "Model routing" (below) routes judgment groups to; every unit they read (parts (2.9) C3.1, (2.10) C4.2,
  (2.11) the accelerated groups: C4.1, C4.4, C3.4, C4.5, C2.5, C1.1, C2.6, C3.6, C4.6) is re-read in an Opus 5.5 session,
  blind to the earlier reading, before the Report or Paper prose describes those scores. The 8 C4.1 and 10 C2.5 units still
  on a pre-v2.0 clause list are re-read on v2.0's clauses in the same pass. `blind_review.py` (Session 69) is the shared
  module: `blind_view()` shows a unit's v2.0 clauses and cached sources with no verdict, status, estimate or source of the
  prior reading; `compare_unit()` and `compare_group()` compare the new reading with the prior one and record agree or
  revise, by clause status and verdict only (reworded text is not a revision). Revisions are applied by generator (never
  by hand); a change to CCO-PTF-CIP-SZH's units waits for the owner (decision 57.2). The group order is "Next work" below.
- **Stage 3b's first group done (Session 71, ledger S54): C4.5 and C3.4**, 24 units. The blind readings were committed
  and pushed as checkpoint `8b6428c` before Session 65's readings were opened (`blind_s71.py` holds them unchanged);
  blind against prior, 1 agree and 23 revise, mostly C4.5's clause 2, which Session 65 left not estimated for 16 of
  17 units; 8 verdicts differed, and the record's reconciliation (protocol 5.3) returned three to the prior's 0.0
  (China, Doughnut Economics, Sovereign Wealth Fund Statism on C4.5, each flagged toward 0.5). **Final: five verdicts
  change**, applied by S61's generator: Participatory Economics C4.5 0.5 to 1.0 (flagged toward 0.5), Stakeholder
  Capitalism C4.5 0.5 to 0.0, Singapore C4.5 0.0 to 0.5, FALC C3.4 0.5 to 0.0, Libertarian Minarchism C3.4 0.0 to 0.5.
  No CCO-PTF-CIP-SZH verdict changes. Integral's C3.4 holds at 0.5, flagged toward 1.0. Three flags could change a
  tier or first place: PE's C4.5 (first place shared again), Sovereign Wealth Fund Statism's C4.5 toward 0.5
  (Potentially Adequate) and Islamic Finance's toward 0.0 (Structurally Inadequate). Readings 4.5.1 to 4.5.4 and
  3.4.1 to 3.4.5 are in the record, section 4.
- **Stage 3b's second group done (Session 72, ledger S55): C4.1**, 23 units on v2.0's two clauses (part (2.11)'s 15
  and part (b6)'s 8 designs, decision 69.2). Checkpoint `4c8bc9f` holds the blind readings before the priors were
  opened. Blind against prior, 5 agree (the five configured economies read on national accounts) and 18 revise: the
  8 designs' clause-count difference, 8 clause-status changes (five mechanisms out of reach rather than not shown,
  D28(c); Centrally Planned Socialism, Market Socialism and MMT read from their own sources), and **two verdicts,
  both standing on reconciliation: Libertarian Minarchism 0.0 to 0.5** (its programme's no-debt rule; flagged toward
  0.0) **and Stakeholder Capitalism 0.0 to 0.5** (the host economy's positive net saving, as the prior read Status
  Quo; flagged toward 0.0). No CCO-PTF-CIP-SZH verdict changes. Qatar's 1.0 confirmed blind; its flag toward 0.5 now
  rests on the debt's path with no fiscal rule (24.9% of GDP in 2014 to 72.6% in 2020), since adjusted net savings
  answers the prior's depletion ground. Singapore's flag toward 1.0 lapses (gross debt governs). No flag of the group
  changes a tier or first place. Readings 4.1.1 to 4.1.4 are in the record, section 4.
- **Stage 3b's third group done (Session 73, ledger S56): C4.4 and C4.2**, 33 units (part (2.11)'s 17 on C4.4, part
  (2.10)'s 16 on C4.2). Checkpoint `7a6e0df` holds the blind readings before the priors were opened. Blind against
  prior: C4.4 4 agree, 13 revise; C4.2 1 agree, 15 revise; mostly mechanisms out of reach rather than not shown
  (D28(c)) and C4.2's clauses 3 and 4, which Session 64 could not read and this session read on Fanning et al. (2022)
  and O'Neill et al. (2018), cached. Eleven verdicts differed; the reconciliation returned three to the prior's
  (Doughnut Economics' C4.4, Singapore's C4.4 and C4.2, each flagged toward 0.5). **Final: eight verdicts change**:
  C4.4 FALC, Islamic Finance, Stakeholder Capitalism and UBI 0.0 to 0.5; C4.2 China, Islamic Finance and Sovereign
  Wealth Fund Statism 0.0 to 0.5, Centrally Planned Socialism 0.5 to 0.0. No CCO-PTF-CIP-SZH unit in the group. One
  tier changes (Sovereign Wealth Fund Statism to Potentially Adequate), so ledger D56 asks the owner to confirm. Four
  flags would change a tier: Market Socialism's and Sovereign Wealth Fund Statism's C4.2 toward 0.0, Singapore's C4.4
  and C4.2 toward 0.5. Readings 4.4.1 to 4.4.4 and 4.2.1 to 4.2.6 are in the record, section 4. The owner confirmed
  D56 (decision 74.1).
- **Stage 3b's fourth group done (Session 74, ledger S57): C1.1 and C3.1**, 30 units (part (2.11)'s 14 on C1.1, part
  (2.9)'s 16 on C3.1), and Nordic Social Democracy's C1.1 (part (b3)) on the Nordic finding. Checkpoint `8962db7`
  holds the blind readings before the priors were opened. Blind against prior: C1.1 5 agree, 9 revise; C3.1 4 agree,
  12 revise; mostly clauses the prior left not shown that the blind reading estimated short (the Societal Poverty Line
  series, the US 2020 record, the dividends' scale) and mechanisms out of reach (D28(c)). Four verdicts differed (all
  blind 0.0 against 0.5); the reconciliation returned Centrally Planned Socialism's C3.1 to the prior's 0.5 (the 1941
  mobilisation; flagged toward 0.0). **Final: three verdicts change**, each 0.5 to 0.0 and flagged toward 0.5:
  Doughnut Economics' C1.1 and C3.1 (no instrument adopted, as on C4.5 and C4.4), Qatar's C3.1 (coverage 4.1%). No
  tier changes; no flag changes a tier or first place; no CCO-PTF-CIP-SZH unit; no mechanism at 0.0 on either reading.
  **The Nordic finding (open item (d)) is resolved**: on the Societal Poverty Line the headcount rose in all four
  Nordic economies (Sweden 9.8% in 2005 to 12.4% in 2023), so Nordic Social Democracy's C1.1 clause 1 is short (part
  (b3) cleared it on the unit's unsourced "94-96%") and part (b3)'s flag toward 1.0 is withdrawn; the verdict holds at
  0.5 (decision 74.5). Readings 1.1.1 to 1.1.5 and 3.1.1 to 3.1.6 are in the record, section 4.
- **Stage 3b's fifth group done (Session 75, ledger S58): C2.1, C2.4, C2.3 for the configured economies (18 first
  readings) and C2.5 (23 blind readings**, part (2.11)'s 13 and part (b5)'s 10 on v2.0's three clauses). Checkpoint
  `6fbcfed` holds the readings before the priors were opened. **First readings:** clause 1 measured for the first
  time (Gallup freedom share; IDEA voting-age turnout; EU-SILC and the OECD Time Use Database), every clause status
  recorded; two first readings (China's and Qatar's C2.1, 0.5) reconciled to the held 0.0 on the prior's evidence
  (state-directed labour transfers; no safety net for non-citizens), so **no verdict moves** on C2.1, C2.4 or C2.3.
  Session 70's two gaps are settled: the OECD Trust Survey covers none of the four economies outside Europe (C2.4's
  clause 3 structurally unmeasurable for them), and the OECD's current Time Use dataflow covers six of the eight
  economies. **C2.5:** 1 agree, 22 revise, seven verdicts differ; MMT + Job Guarantee reconciled to the prior's 0.5 (a
  dispute within its own literature). **Final: six C2.5 verdicts change**, each flagged toward the prior's: Centrally
  Planned Socialism 0.5 to 0.0 (exit and non-work criminalised); Degrowth, FALC, Market Socialism and Nordic Social
  Democracy 0.0 to 0.5 (the prior's v1.4 "near-universal participation" reading, which no source shows as a bar to
  exit); Universal Basic Income 0.0 to 1.0. No CCO-PTF-CIP-SZH verdict changes; no mechanism at 0.0. **One tier change
  with the earlier groups (UBI to Partially Adequate), so ledger D57 asks the owner.** Three flags would change a tier
  or first place (UBI's toward 0.0; CCO's toward 1.0 and PE's toward 0.0, each sharing first place). C2.5's two 0.0
  anchor examples (NSD, Degrowth) move to 0.5. Readings 2.1.1 to 2.5.5 are in the record, section 4.
- **Stage 3b's sixth group done (Session 76, ledger S59): C2.6, C3.6 and C4.6 for the 17 designs and mechanisms (51
  blind readings)**, which Session 65 had scored 0.5 on a stated rule without reading their sources. Read from the
  designs' own texts (16 passages cached: the Libertarian Party platform, CCO's research hub, Integral's white paper,
  participatoryeconomics.info, Ostrom's Nobel lecture, the Levy Institute's job-guarantee paper, BIEN, *Progress and
  Poverty*, the WEF's stakeholder metrics) and the cited books' chapters. Checkpoint `600c994` holds the readings before
  the prior was opened. **43 agree, 8 revise on clause statuses only; no verdict changes**, no tier, first-place or
  CCO-PTF-CIP-SZH change. The clause changes stand on sources the rule did not read: Libertarian Minarchism's C2.6
  clears consent and the limits of compulsion (clause 1 at the bar, 50 to 56 of 60, flagged toward 1.0) and its C4.6 is
  short on regulation (medicines' licensing abolished); Stakeholder Capitalism's C3.6 clears clauses 1 and 2 on the
  market economies' 1999-2019 record; Participatory Economics' C4.6 clears clause 2 (the affected parties' compensation
  procedure); four mechanisms come within reach of a clause (MMT + Job Guarantee and Universal Basic Services on C2.6,
  Islamic Finance on C3.6, Ostrom-Style Commons on C4.6). Five flags; two would move a tier or first place: Integral's
  C2.6 toward 0.0 (to Partially Adequate) and Participatory Economics' C2.6 toward 0.0 (first place shared with
  CCO-PTF-CIP-SZH at 16.0), each on the 0.0 band's "subordinates due process to allocation with no independent
  adjudication". Readings 2.6.1 to 4.6.4 are in the record, section 4.
- **Stage 3b's seventh group done (Session 77, ledger S60): C2.6, C3.6 and C4.6 for the six configured economies (18
  blind readings)**, which Session 65 had read on Freedom House's 1-7 rating and PWT 10.01, with the law-in-force
  clauses and C4.6's mortality clause not shown and C3.6's clause 3 not assessed. Read on the law in force (the United
  States, Denmark, Finland, Sweden, Norway's consent law, the Soviet Fundamentals of 1969, China, Singapore; Qatar's
  statutes not reachable), Freedom House's 0-60 score and F1 with V-Dem, PWT 11.0 (2003-2023), the Poverty and
  Inequality Platform, Easterly and Fischer (1995) read as page images, the OECD's GBD 2019 mortality dataset and the
  WJP's sub-factor 6.2. Checkpoint `3cdf73d` holds the readings before the prior was opened. **All 18 revise; four
  verdicts change, all on C3.6:** Status Quo, China and Singapore 0.5 to 1.0 (clause 3 read; Singapore's TFP rising on
  PWT 11.0); Centrally Planned Socialism 0.0 to 0.5 (output per worker rose in 1970-87, so D28(f) bars 0.0 though TFP
  fell, flagged toward 0.0). C2.6 and C4.6 keep every verdict (C2.6: the US 49 of 60, the Nordic four's clause 3 short in
  Sweden and Finland, China and the Soviet Union 0.0; C4.6: pollution mortality fell 1999-2019 in all seven current
  economies, the US short on the PREP Act's immunity, China, Singapore and Qatar short on Freedom House's F1, the Soviet
  Union 0.0). No tier, first-place or CCO-PTF-CIP-SZH change. Eight flags, none moving a tier or first place. Readings
  2.6.1 to 4.6.4 are in the record, section 4.

## Next work, in order

**First: Session 85, Opus 5.5 at high** (S42, the Paper v2.0 disclosures, then S44, the limits page; judgment prose on
settled scores). Then S73 (Report v2.0 front matter and Part II, Opus 5.5 at high), then S43 (landing, Sonnet 5.5 at
medium, which first fills I13's template fields by generator), then S49 (the PDF, Sonnet 5.5). Items 10 to 12 below say
more.

Stage 3b, the blind re-read (decisions 69.1, 69.2), ran Sessions 70 to 78 (complete); stage 4 (the Report and Paper prose) and
landing now run Sessions 79 to 83. Every blind-review session works the same way, on `blind_review.py` (built Session
69) and `pass_common.py`: read the unit blind first (`blind_view()`: the v2.0 clauses and the cached sources, never the
prior verdict or reading), record the new reading, only then reveal the Sonnet reading and record agree or revise
(`compare_unit()`). Push a checkpoint after each criterion if the group is long. Each session's ids are the ledger's
(`ArtifactData`, `projects/neec`); mark a step `done` and move it to the archive as its session finishes.

**Done: Session 70** (Sonnet 5.5 at medium; ledger S53 archived; addresses I6 partly). Evidence
caches for the shortcuts: cached (`evidence_cache_s70.py`, all ten files verified by digest, harness v40, 116
checks) -- the WHR 2026 statistical appendix (C2.1, defines the Gallup measure but not a fetchable country table:
`data.worldhappiness.report`'s API needs a request token this session didn't have); four WHO GHO mortality
queries (C4.6 clause 1: only unintentional poisoning has a usable 20-year series for the four configured
economies; air pollution and WASH mortality are each pinned to a single recent year in the API as queried); the
IDEA turnout codebook (C2.4 clause 1: methodology only, no country table -- the live query tool is
client-rendered); two US CFR sections on federal quarantine/judicial review (C2.6 clauses 2-3, United States
only); the Easterly and Fischer (1995) NBER working paper, a scanned PDF with no text layer (C3.6, Centrally
Planned Socialism -- a future session reads it as images, or OCRs it); and `designs_index_s70.json`, a citation
index (not full text) of the 17 designs' and mechanisms' own primary literature for C2.6/C3.6/C4.6, since ten of
the 17 are commercially published books and the seventh (CCO) point to the simulation repository's own docs,
not yet cloned for this. **Left open, each with a note in its criterion's `evidence_cache/` directory** (prose,
not harness-checked): China/Singapore/Qatar law-in-force sources (C2.6, C4.6 clause 2: leads only, from search,
not primary text); the OECD Trust Survey's country coverage for C2.4 clause 3 -- search suggests the United
States, China, Singapore and Qatar may all be outside it, which would make the clause structurally unmeasurable
for this unit's whole configured-economy set, not merely unmeasured (session 75 should confirm, oecd.org itself
refused this container); C2.3 clause 2 (OECD/HETUS time-use) -- HETUS covers only EU states, bls.gov refused the
container, and the OECD's Time Use Database was not located in its post-2024 SDMX system. **This session's own
network access was denied everything but github.com at the start** (the environment's policy; the owner
broadened it mid-session after being asked) -- a session picking up stage 3b's remaining network-dependent work
should check its own access early, not assume the prior sessions' access carries over.

**Done: Session 71** (Opus 5.5; ledger S54 archived; I8's first item ticked). The blind re-read of C4.5 and C3.4
(Position above; `NEEC_BlindReview_s71.md`). It also showed a method point for the sessions that follow: Session 65
often left a clause not estimated ("no ... evidence is stated beyond the published rationale") and cleared a clause on
a rationale's assertion; a blind reading should go to the unit's own sources (its scoring document's evidence, the
design's literature) rather than the published rationale alone, and should commit its readings as a checkpoint
before the prior is opened, as `8b6428c` did. Ledger D55 (apply the five changes; default yes) and I9 (two
consistency items outside stage 3b's scope) were added for the owner.

**Done: Session 72** (Opus 5.5 at high; ledger S55 archived; I8's second item ticked). The blind re-read of C4.1
(Position above; `NEEC_BlindReview_s72.md`). Two things for the sessions that follow: the units' own programmes and
literature again decided both verdict changes, so read them, not the published rationale; and a session that lists a
scoring document's or the Report's headings sees the criterion's published score in the heading, so search them only
with the criterion's lines and sections filtered out (this session saw two such lines by accident and disclosed them,
record section 2).

**Done: Session 73** (Opus 5.5 at high; ledger S56 archived; I8's third item ticked). The blind re-read of C4.4 and C4.2
(Position above; `NEEC_BlindReview_s73.md`). Two things for the sessions that follow: the prior twice placed a
mechanism at 0.0 on protocol 2.1's first condition while holding the others at 0.5 on the same pattern (Islamic Finance
and UBI on C4.4, Islamic Finance and Sovereign Wealth Fund Statism on C4.2), so check the class reading in the groups
left; and Session 64's C4.2 clauses 3 and 4 were left unshown for want of data that the White Rose and Springer copies
of Fanning et al. (2022) and O'Neill et al. (2018) supply (`evidence_cache/C4.2/`).

**Done: Session 74** (Opus 5.5 at high; ledger S57 archived; I8's fourth item ticked). The blind re-read of C1.1 and
C3.1, and the Nordic finding (Position above; `NEEC_BlindReview_s74.md`). Two things for the sessions that follow:
`evidence_cache/C3.1/index.json` carries each unit's v1 published score (Session 74 saw two before its checkpoint), so
list a cache with `blind_view()` and open an index only after the checkpoint; and a scoring document's headings carry
its v1 scores (Session 74 saw Sovereign Wealth Fund Statism's), so list them with the criterion's lines filtered out.

**Done: Session 75** (Opus 5.5 at high; ledger S58 archived; I8's fifth item and I6's item (b) ticked). The first
readings of C2.1, C2.4 and C2.3 for the configured economies and the blind re-read of C2.5 (Position above;
`NEEC_BlindReview_s75.md`). Three things for the sessions that follow: the prior held six C2.5 units at 0.0 on the
v1.4 band text alone, so in the groups left check whether a 0.0 rests on a source or only on a band's wording; a
filtered search should drop a scoring document's sections for every criterion of the group, and even then can show a
prose line naming another criterion's score (record, section 2); and the World Happiness Report's data application is
reachable from the container's headless Chromium (`evidence_cache_s75.py`).

**Done: Session 76** (Opus 5.5 at high; ledger S59 archived; I6's item (a) ticked). The blind re-read of C2.6, C3.6
and C4.6 for the 17 designs and mechanisms (Position above; `NEEC_BlindReview_s76.md`). Three things for the sessions
that follow: these three criteria's priors are in `rescoring_s65.NEW_UNITS`, not in `pass_common`'s merged units, so
`blind_s76.prior_units()` is the pattern and S61's generator must place their final readings where `NEW_UNITS` feeds
the v2 files; a PDF passage's line numbers in the cache are Python's (`splitlines()` breaks at form feeds), not
`grep -n`'s; and the Davos Manifesto, the IGP's UBS report, Norway's statutes and the LETSystem manual did not serve
the container (cited, not cached, `evidence_cache/C2.6/sources_s76.md`).

**Done: Session 77** (Opus 5.5 at high; ledger S60 archived; I6's item (c) and I8's sixth item ticked). The blind
re-read of C2.6, C3.6 and C4.6 for the six configured economies (Position above; `NEEC_BlindReview_s77.md`). Three
things for the sessions that follow: the harness copies the whole `evidence_cache/` tree into every check, so a session
that adds files to a directory an earlier blind script lists must set them aside in that script (`blind_s76.LATER`);
pages served dynamically (Freedom House, Wikisource, Singapore Statutes Online) change their raw digest on every fetch,
so `evidence_cache_s77.py --fetch` reproduces the passages, not the extracts' headers; and D28(f) holds a configured
economy at 0.5 on C3.6 whenever one clause clears, though the band's text reads "productivity *or* TFP declining"
(Centrally Planned Socialism, Qatar: the limits page should say so).

**Done: Session 78** (Sonnet 5.5 at high; ledger S61 archived; I8's last item ticked). The blind re-read's final readings
applied (Position above; `NEEC_FinalApplication_s78.md`). `final_pass.py` lays the seven groups' `FINAL` dictionaries
(221 units; Session 74's `EXTRA_FINAL`, Session 75's `FIRST_FINAL`) over the pass: the 26 published criteria's units into
`pass_common`'s merged units, the 69 class N units into `rescoring_s65.NEW_UNITS`'s form; `apply_final_s78.py` writes
`neec_corpus_v2.json`, `neec_scores_v2.csv`, `summary_blocks_v2.json` and the record by `apply_pass_s65.build()`'s logic with
that state, and `build_evidence.py` and `build_site.py` were rerun. The Session 65 versions of the three files are kept as
`*_s65_snapshot.*`, which `apply_pass_s65.py` and the blind scripts now read. Three things for the sessions that follow: the
site's `provisional_note` stays until Session 82; the Report and Paper prose (Sessions 79 to 81) must describe the standing
above, not the pass's; and the evidence reports now carry each blind-read unit's final reading with a link to its blind record
(`NEEC_BlindReview_s7x.md`, no per-unit line: the records are tables).

**Done: Session 79** (Opus 5.5 at high, at the owner's request in place of S41). The owner took up the CCO-PTF-CIP-SZH
scores below 1.0 and asked that three be reconsidered; after the reconsideration he decided to apply them now and to adopt
a rule for C3.4's clause 4 that reaches four other entries (decisions 79.1 to 79.4, `NEEC_OwnerDecisions_s79.md`). Applied
by generator: `owner_s79.py` holds the seven revised units (one clause each, the others carried), `final_pass.owner_state()`
lays them over the final readings, `apply_owner_s79.py` writes the v2 files and the record; `apply_final_s78.py` now writes
the Session 78 snapshots; `build_evidence.py` names the owner's decision and links its record; `evidence/`, `docs/` and
`README.md` regenerated; harness v49, 135 checks. The owner then set the next step: an outside blind review before any
prose (decision 79.6, `NEEC_OutsideReview_Plan_s79.md`), with Jev as a second instrument. Decided: below.

1. **Done: Session 81 (called 80b)** (Sonnet 5.5 at medium; ledger S63 done, I11 and D63 opened). The owner launched the run; the
   session read the results, found Jev's gap and recorded it (decisions 81.1 to 81.4). Nothing was copied or pushed to
   `compassionism-sim-results`.
2. (Sessions 72 to 78, done above.)
3. (Session 74, done above.)
4. (Session 75, done above.)
5. (Session 76, done above.)
6. (Session 77, done above.)
7. **Done: Session 78** (ledger S61, below). The plan that Session 78 followed, for the record: apply every "revise" through the generator (never by
   hand), rerun `build_evidence.py` then `build_site.py`, run the harness, write the standing table. List any
   CCO-PTF-CIP-SZH change for the owner (decision 57.2; it waits, per decision 69.4/D38's rule below). Update this file's
   provisional standing and the Report and Paper inputs. The blind groups' final readings go in as parts of the pass
   (`pass_common.PARTS`), one per group, after part (2.11): Session 71's is `blind_s71.FINAL` (24 units; the
   owner confirmed ledger D55, so all five are applied, decision 72.1) and Session 72's is `blind_s72.FINAL` (23 units, two
   verdict changes; the 8 part (b6) designs' clause lists move to v2.0's two) and Session 73's is `blind_s73.FINAL` (33
   units, eight verdict changes, one tier change; ledger D56, confirmed by the owner, decision 74.1) and Session 74's
   is `blind_s74.FINAL` (30 units, three verdict changes, no tier change) with `blind_s74.EXTRA_FINAL` (Nordic Social
   Democracy's C1.1, part (b3)'s unit: clause statuses and flag only, decision 74.5), and Session 75's is
   `blind_s75.FINAL` (23 C2.5 units, six verdict changes, one tier change with the earlier groups; ledger D57) with
   `blind_s75.FIRST_FINAL` (18 configured-economy units of C2.1, C2.4 and C2.3: clause statuses and flags, no verdict
   change, decision 75.2), and Session 76's is `blind_s76.FINAL` (51 units of C2.6, C3.6 and C4.6, no verdict
   change, eight clause statuses revised, decision 76.3; held in `rescoring_s65.NEW_UNITS`'s form, not the merged
   units'), and Session 77's is `blind_s77.FINAL` (18 configured-economy units of C2.6, C3.6 and C4.6, four C3.6 verdict
   changes: Status Quo, China and Singapore 0.5 to 1.0, Centrally Planned Socialism 0.0 to 0.5; decision 77.3; the same
   form as Session 76's), and the pass's `UNITS` form
   carries each unit's `flag` and `zero`. Then rerun `apply_pass_s65.py`'s logic as a new generator for the v2 files.
8. **Done in part: Session 80** (Opus 5.5 at high; ledger S63; decisions 80.1 to 80.8). Built: the kit, the leak check
   in the harness, the runner, the workflow, the pre-registration; not launched (decision 80.8; item 1). The plan as it
   stood: the outside blind review, built and launched
   (`NEEC_OutsideReview_Plan_s79.md`, sections 3 to 6): the kit and per-unit source packs (primary sources only; no
   score, reading, rationale, flag or record), `outside_kit_check.py` in the harness (fails on any leak), the runner
   (a free-tier model, decision 79.8, as a scheduled GitHub Actions job in `BetterToBest/compassionism-sim-results`,
   `neec-outside-review/<run id>/`: resumable, within the tier's daily limits, pushing `results/` and a heartbeat every run), the
   Jev pass over every clause, the JSON schema, and the pre-registered comparison rules, committed before the run. Dry
   run on three non-CCO units. Needs the owner's setup (S66).
9. **Done: Session 82** (Sonnet 5.5 at medium; ledger S64): `compare_outside.py` and `NEEC_OutsideReview_Result_s82.md`.
10. **Done: Session 83** (Opus 5.5; ledger S65 done; I9 settled, D65, D66 and I12 added). The 177 disagreements adjudicated
    (`NEEC_Adjudication_s83.md`, `adjudicate_s83.py`, `apply_adjudication_s83.py`); 18 verdicts changed by generator; four
    readings to the owner; the outside result on every CCO-PTF-CIP-SZH and owner-decided cell published (evidence reports and
    the record, section 6); I9 settled (decision 83.10); the weighting robustness rerun on the v2 corpus (`weighting_s83.py`).
11. **Done: Session 84** (Opus 5.5 at high; ledger S67, S68, S69 done, S41 drafted; decisions 84.1 to 84.10;
    `NEEC_OwnerItems_s84.md`). The owner's answers to D66 and D67 applied by generator (`owner_s84.py`,
    `apply_owner_s84.py`); CCO-PTF-PTH-SZH-CIP C3.4's clauses 1 and 3 sourced; Participatory Economics' C1.2b 0.5 by rule 4
    (I12 item 1); the standing with and without every owner decision recorded (the record, section 5); the entry renamed
    through `display_names.py` (S69); Report v2.0 Part I drafted, all five domains (`NEEC_Report_v2_0_Part_I.md`, its
    scorecards generated by `build_report_v2.py`, decision 52.8; its prose by hand). **The scores freeze at the `s84` tag**
    (decision 83.13, moved on), except through the push-back route (S72). The owner's half of I7 stays the owner's.
12. **Sessions 85 to 88, the prose and landing**, in the ledger's order: S42 Paper v2.0 disclosures (Opus 5.5 at high; the
    owner's decisions with the standing with and without each, from `NEEC_OwnerItems_s84.md` section 5; the conflict of
    interest in the body; the outside review's result and its adjudication; that on the readings alone CCO-PTF-PTH-SZH-CIP
    stands fifth at 14.5 and Market Socialism, Nordic Social Democracy and Participatory Economics share first at 15.5; the
    name change), S44 the limits page (Opus 5.5 at high; open items (a) to (e) below, the class notes of
    `NEEC_Adjudication_s83.md` sections 7 to 9, I12 items 2 and 3, and the clause readings that rest on a design's own text,
    such as CCO-PTF-PTH-SZH-CIP C5.3's clauses 2 to 4), S73 the Report's front matter and Part II (Opus 5.5 at high; the
    comparative analysis on the settled standing and `weighting_s83.py`'s four states), S43 land the drafts (Sonnet 5.5 at
    medium: first fill I13's template fields by generator and regenerate `evidence/` and the Report's scorecards; then
    remove `provisional_note`, rebuild, harness, pull request), S49 the PDF (Sonnet 5.5).

This order is also in the ledger (`steps` S42, S44, S73, S43, S49, each with its own model and effort; `next`); a
session that finishes early, runs long, or finds a group needs splitting updates both there and here.

**Open items, each folded into a session above (none changes a verdict as recorded; each is a challenge route until
then):** (a) the 17 designs and mechanisms on C2.6, C3.6 and C4.6, 0.5 by a stated rule — read from their own texts in
session 76 (decision 76.3: no verdict moves; the limits page should state that Integral's and Participatory
Economics' C2.6 sit near the 0.0 band, each flagged, and that Libertarian Minarchism's C2.6 clause 1 is at the bar); (b) clause 1 of C2.1, C2.4 and C2.3 for the configured economies — read in session 75 (decision 75.2: measured, no
verdict moves; C2.4's clause 3 is structurally unmeasurable for the four economies outside Europe, which the limits
page should state); (c) the law-in-force clauses of C2.6 and C4.6, and C4.6's mortality clause — read in session 77 (decision 77.3:
four C3.6 verdicts move, none on C2.6 or C4.6; the limits page should state that Qatar's statutes and Norway's
compulsion and liability acts were not reached, that no economy's record of claims decided and paid was named, that
C4.6's mortality clause rests on the GBD 2019's crude rates to 2019, and that D28(f) holds Centrally Planned Socialism's
and Qatar's C3.6 at 0.5, `NEEC_BlindReview_s77.md`, section 10);
(d) the Nordic poverty finding — resolved in session 74 (decision 74.5: Nordic Social Democracy's C1.1 clause 1
short, its flag toward 1.0 withdrawn, the verdict 0.5 unchanged; the limits page should state that C1.1's 1.0 anchor
text cites the "94-96%" that v2.0's measure does not bear out, `NEEC_BlindReview_s74.md`, sections 7 and 10); (e) ledger I9 (Session 71): Libertarian
Minarchism's and Centrally Planned Socialism's C4.5 held at 0.5 by D28 while Status Quo, Stakeholder Capitalism and
Qatar are 0.0 on the same pattern, and C3.4's 16 earlier-read units carrying clause 3 on v1.4's wording -- for the
owner or a later session to decide (Session 78 did not) (`NEEC_BlindReview_s71.md`, section 9); **settled in Session 83 (decision
83.10)**: Libertarian Minarchism's C4.5 is now 0.0 on reading 4.5.3, Centrally Planned Socialism's holds at 0.5 (4.5.3's 0.5
condition), and clause 3 on v2.0's wording clears for every C3.4 1.0 while no other verdict turns on it.
13. **CCO-PTF-CIP-SZH's other eight simulation units:** the owner answered the paused item directly in the ledger
    (decision 69.4/D38): scores that would move CCO up are applied when the blind re-read confirms them; scores that
    would flag it down are held, for the site's push-back feature once that is ready. `NEEC_CCO_Paused_Readings_s67.md`
    (Session 67) lists the eight. The blind groups read CCO's units on their criteria under this rule (Session 75's
    C2.5 and Session 76's C2.6, C3.6 and C4.6 agreed at 0.5); Session 77's group held no CCO unit.
14. The site's contribution route (the Contribute page) is how users challenge a score or threshold; no code change needed.

## Decided (Session 84; `NEEC_OwnerItems_s84.md`, section 7)

**84.1** (owner, recorded; ledger D66) Degrowth's and Participatory Economics' C3.4 to 0.5, the adjudication's reading.
**84.2** (owner, recorded; ledger D67, superseding D65's hold under 69.4) CCO-PTF-PTH-SZH-CIP's C2.2 and C5.3 to 0.5.
**84.3** (correction to the record) CCO-PTF-PTH-SZH-CIP C3.4's clauses 1 and 3 re-read on cited sources (the Hub's inflation
paper, integrated framework, CIP paper and PTH charter template); both clear; the verdict holds at 1.0 on 79.3. **84.4**
(correction under the delegation; I12 item 1) Participatory Economics' C1.2b 1.0 to 0.5 by rule 4 of 83.4. **84.5** (owner,
recorded; D68) the entry shown as CCO-PTF-PTH-SZH-CIP through `display_names.py`; key and code unchanged; earlier records keep
the old name. **84.6** (record) I12 items 2 and 3 to the limits page (S44). **84.7** (owner, recorded; D69 and its note)
v2.0 lands with 23 entries; OEIAS (S70) the 24th and Claude's system (S71) the 25th, both in v2.1. **84.8** (optional,
tooling) the layer, the generator, the Session 83 snapshots, `weighting_s83.py`'s four states, harness v53. **84.9**
(method, optional) Report v2.0 Part I is ordered domain, criterion, entry; its scorecards are generated by
`build_report_v2.py` from the units' readings and the published rationales (decision 52.8), checked by the harness; the prose
is by hand. **84.10** (record; ledger I13) three of Nordic Social Democracy's stored readings (C4.3, C4.4, C5.4) carry unfilled
template fields from `rescoring_s48.py` to `rescoring_s50.py`; scores unaffected; filled by generator before landing (S43).

## Decided (Session 83; `NEEC_Adjudication_s83.md`, section 10)

**83.1 to 83.3** (owner, recorded) D63 (Jev's windows), D64 (the comparison's five readings; the owner added that a further
study may be set up if wanted: none was needed) and I11 confirmed. **83.4** (method) the adjudication rule: the protocol
governs; the sources in order (pack, NEEC's cited sources, the reader's named sources, checked where reachable; Jev a check,
never a verdict); silence is not clearance on either side ("as audited" clearances do not stand against a reading that finds
no source; a reader's clearance on a plan or claim does not stand where the threshold asks for a figure); one reading per
class; hold where both readings are defensible, keeping the reader's as the close call; the owner's cells adjudicated alike
but never changed. **83.5** (corrections) the 18 verdict changes (Position above). **83.6** (corrections, record) INT C3.2
clause 2 (the white paper does specify a one-way monetary boundary, section 11.6; still not shown), INT C5.3 clause 4
(cleared), SWF C3.4 clause 3 (v2.0's wording). **83.7** (optional) ten new close calls on held verdicts. **83.8** (for the
owner, D65) CCO-PTF-CIP-SZH's C2.2 and C5.3 read 0.5; held at 1.0 under 69.4. **83.9** (for the owner, D66) Degrowth's and
Participatory Economics' C3.4 read 0.5 (decision 79.4's condition, clauses 1 to 3 cleared, rests on the published rationale's
words for clauses 1-2 and 2); kept at 1.0. **83.10** I9 settled (Next work, open item (e)). **83.11** (optional, tooling)
`apply_owner_s79.py` writes the `*_s79_snapshot` files, which `compare_outside.py` and `outside_kit.py` read (same bytes);
`final_pass.adjudicated_state()`; `build_evidence.py` gives the outside review's verdict and outcome on 198 sections; harness
v52, 145 checks. **83.12** (optional, analysis) `weighting_s83.py`. **83.13** (correction to the plan) the scores freeze at the
`s83` tag except the four owner items. Consistency notes outside the adjudication's scope (PE C1.2b's class W 1.0; C2.2's
means-tested floors; C2.1's one-year or three-year measure) are ledger I12.

## Decided (Session 80; `NEEC_Project_Handoff_80.md`, section 2)

**80.1** (owner, in the ledger, 2026-10-19) D58, D59 and D60 confirmed: the decisions 79.1 to 79.4 stand as applied; the
outside review reads all 667 units in priority order, closed to the source packs (no web search); I6 and I8 confirmed
resolved. Session 79's late commit (decision 79.8, free tiers) was merged into this branch. **80.2** (correction) GitHub
Models, which the owner's setup tested, was retired on 2026-07-30 (GitHub changelog); its endpoint still answers HTTP 200
but returns no completion, as the owner's `test-keys` run shows. The reader moves to OpenRouter's free models (20 calls a
minute; 50 a day, or 1,000 a day once $10 of credit has ever been bought). **80.3** (optional, method) the source packs:
a cache file quoting one design's own documents goes to that design's units only, every other screened cache file to
every unit of its criterion; CCO-PTF-CIP-SZH and Integral, the two designs with full public texts, also get up to 40,000
characters of their documents' passages, chosen by BM25 against the criterion's text; the criteria's worked examples
(which cite systems with their v1 scores) and every protocol or criterion sentence naming a system, record, script or
session are dropped without a marker (R8); the author's name is redacted to "the author"; where a pack is silent the
reader may use its own knowledge, labelled "closed-book:". **80.4** (optional; ledger D61, the owner may change it) the
reader is `nvidia/nemotron-3-ultra-550b-a55b:free` (open weights, NVIDIA, 1M context), at temperature 0.6, seed 80,
reasoning effort high; `thinkingmachines/inkling:free` is the alternative; set by the repository variable
`READER_MODEL`. **80.5** (optional, method) one call per unit with the whole pack in the prompt, in place of the plan's
`READ:` turns; there is no `SEARCH:` (80.1). **80.6** (optional, method) Jev reads the 294 units that have a pack (800
clauses), twice; the 373 closed-book units give Jev no evidence to judge. **80.7** (optional, tooling) the workflow runs
every 4 hours for up to 330 minutes, pushes every 20 minutes, keeps the dry run in its own folder, and disables its
schedule at `DONE`; harness v50, 140 checks. **80.8** (blocker, for the owner) the Claude GitHub App has no access to
`compassionism-sim-results` (git push and the API both refused, 403), so the kit, runner and workflow are not there yet
and nothing has run; ledger S66 rewritten with the steps. A known asymmetry for Session 81's report: CCO-PTF-CIP-SZH and
Integral are read on their own documents on every criterion, while most book-published designs are closed-book; the
pre-registration reports closed-book units apart.

## Decided (Session 79; `NEEC_OwnerDecisions_s79.md`)

From the owner (2026-10-19; ledger D58 to D60): **79.1** CCO-PTF-CIP-SZH C1.2a 0.5 to 1.0, read as decision 58.1 reads
C3.2 (full backing: 91.1% at $60,000, every seed; BLEI Flourishing 76.2%); lifts no other CCO unit. **79.2** C2.5 0.5 to
1.0: exit is leaving the system entirely; the early-exit equity haircut is a stability provision on an asset a non-member
never accrues; changes no other verdict (Mutual Credit's forfeited credit balance stays short). **79.3** C3.4 0.5 to 1.0:
a collapse is a breakdown an adjustment causes, not a smaller allowance's direct effect; the test fixed before the run is
read afterwards, which the record discloses; changes no other entry. **79.4** C3.4 clause 4 is cleared where clauses 1 to
3 are cleared and no record or model shows a collapse caused by an adjustment (as Georgism's): Integral, Participatory
Economics, Degrowth Economics, Ostrom-Style Commons Governance 0.5 to 1.0; departs from protocol 2.3(b) for this clause.
Each revised cell keeps its prior reading as a close call; reopening conditions below. **79.6** the next step is an
outside blind review before any Report or Paper prose, with auto-push and Jev (on free tiers, 79.8) (`NEEC_OutsideReview_Plan_s79.md`).
By this session: **79.5** (optional, tooling) the owner's layer is applied by `final_pass.owner_state()` and
`apply_owner_s79.py`, not by a part of `pass_common.PARTS`; `apply_final_s78.py` keeps writing the Session 78 state as
`neec_corpus_v2_s78_snapshot.json` and its two companions; harness v49, 135 checks. **79.8** (owner, same day) the outside review runs on free tiers, not paid Runpod inference: a free-tier model reads all
667 units in priority order through a scheduled GitHub Actions job in `compassionism-sim-results`, over several days,
and Jev checks every clause (about $1); plan sections 2 and 5 revised. **79.7** (correction) Session 79's
first reply to the owner said a raise of CCO-PTF-CIP-SZH's C3.4 meant Integral's "would need to be considered" too; the
two rest on different clause statuses (short against not shown), and Integral's needs a rule of its own (79.4).

## Decided (Session 78; `NEEC_FinalApplication_s78.md`)

78.1 (optional, tooling) the blind groups' final readings are applied by `final_pass.py` and `apply_final_s78.py`, not by
a part added to `pass_common.PARTS` (which would change the state every earlier blind script computes against); the
Session 65 files are kept as `neec_corpus_v2_s65_snapshot.json`, `neec_scores_v2_s65_snapshot.csv` and
`summary_blocks_v2_s65_snapshot.json`, which `apply_pass_s65.py --check` and `blind_s71.py` to `blind_s77.py` read (their
outputs change only in the file names). 78.2 (corrections, applied as recorded by Sessions 71 to 77; ledger D55 to D57
confirmed, decisions 72.1, 74.1, 76.1) the 28 verdict changes, the clause revisions and the flags of the 221 blind units
now stand in the published v2 files; the two tier changes (Universal Basic Income, Sovereign Wealth Fund Statism) and
Participatory Economics alone first at 16.5 follow; no CCO-PTF-CIP-SZH verdict changes. 78.3 (optional, tooling)
`build_evidence.py` shows a blind-read unit's final reading, names the pass's part and the blind session, links the blind
record, and links every `evidence_cache/<dir>/<file>` named in full (`.md`, `.txt`, `.pdf` and `.html` as well as
`.json` and `.csv`: 776 links, 0 dangling); harness v48, 133 checks (`final_pass.py --selftest`, `apply_final_s78.py
--check` and its negative control). Ledger I9 is not decided here: it stays open for the owner.

## Decided (Session 77; `NEEC_BlindReview_s77.md`, section 9)

77.1 (optional, method) readings 2.6.1 to 2.6.4, 3.6.1 to 3.6.3 and 4.6.1 to 4.6.4: C2.6's clause 1 on Freedom House's
0-60 score for 2025 with V-Dem as cross-check, the Soviet configuration on the 1-7 rating before the reforms of 1987-88;
consent cleared only on a statute, code or constitutional provision covering intervention in general; compulsion
cleared only where every measure lapses at a stated time and is open to a court, with Freedom House's F1 at 0 or 1 as
no independent court (also C4.6's clause 2); C3.6's clause 3 for a configured economy as mean income or consumption
over the Societal Poverty Line at actual hours; C4.6's clause 1 on crude rates, a fall in which is a fall in the
standardized rate. 77.2 (optional, data) PWT 11.0 in place of PWT 10.01, and the OECD's GBD 2019 dataset for C4.6's
clause 1. 77.3 (corrections, for S61) the four C3.6 verdict changes (Status Quo, China and Singapore 0.5 to 1.0;
Centrally Planned Socialism 0.0 to 0.5) and the clause revisions of all 18 units; FINAL adds two flags after the
comparison (Singapore's and Status Quo's C3.6); no tier or first place changes.
77.4 (optional, tooling) `evidence_cache_s77.py`, `blind_s77.py`, harness v47 (130 checks), `README.md` regenerated;
`blind_s76.py`'s listing check sets aside the files Session 77 added (`LATER`), its output unchanged.

## Decided (Session 76; `NEEC_BlindReview_s76.md`, section 9)

76.1 (the owner's answer, recorded) ledger D57 confirmed in the ledger (18 October 2026): Session 75's six C2.5 verdict
changes are applied at S61 as read, Universal Basic Income's move to Partially Adequate included. 76.2 (optional,
method) readings 2.6.1 to 2.6.5, 3.6.1 to 3.6.4 and 4.6.1 to 4.6.4: C2.6's clause 1 for a design as the fifteen Freedom
House questions answered from its own sources, out of reach for a mechanism; C3.6's clauses 1 and 2 for a design
calibrated on the market economies' Penn World Table record where its allocation is theirs unchanged in kind; C4.6's
clause 2 cleared by a levy-funded compensation scheme controlled by those harmed; a mechanism within reach only where it
delivers the service, employment or finance a clause turns on. 76.3 (corrections, no verdict effect) the eight clause
revisions (`NEEC_BlindReview_s76.md`, section 6); the 51 final readings are the blind readings; no verdict, tier or
first place changes. 76.4 (optional, tooling) `evidence_cache_s76.py`, `blind_s76.py`, harness v46 (128 checks),
`README.md` regenerated.

## Decided (Session 75; `NEEC_BlindReview_s75.md`, section 9)

75.1 (optional, method) readings 2.1.1 to 2.1.3, 2.4.1 to 2.4.4, 2.3.1 to 2.3.4 and 2.5.1 to 2.5.5: C2.1's clause 1 as
the Gallup freedom share; C2.4's as voting-age turnout counting non-citizens, clause 2 short where no national
citizen-initiative process exists; C2.3's on EU-SILC and the OECD Time Use Database; C2.5 as the costs the system's own
rules put on leaving, on non-participation and on moving, a silent design whose coherence does not depend on
participation held at 0.5. 75.2 (corrections, no verdict effect) the 18 first readings: clause 1 measured, every clause
status recorded; China's and Qatar's C2.1 reconciled to the held 0.0. 75.3 (corrections) six C2.5 verdict changes,
each flagged toward the prior's: Centrally Planned Socialism 0.5 to 0.0; Degrowth, FALC, Market Socialism and Nordic
Social Democracy 0.0 to 0.5; Universal Basic Income 0.0 to 1.0 (with the earlier groups, a tier change: ledger D57).
75.4 (corrections, no verdict effect) C2.5's clause statuses, the ten part (b5) units on v2.0's three clauses, MMT +
Job Guarantee reconciled to the prior's 0.5, Participatory Economics' clause 2 cleared on Session 71's record. 75.5
(optional, tooling) `evidence_cache_s75.py`, `blind_s75.py`, harness v45 (126 checks), `README.md` regenerated.

## Decided (Session 74; `NEEC_BlindReview_s74.md`, section 9)

74.1 (the owner's, = ledger D56, confirmed in the ledger before Session 74 read it) Session 73's eight verdict changes
on C4.4 and C4.2 are applied at S61 as read, Sovereign Wealth Fund Statism to Potentially Adequate, flagged toward
0.0. 74.2 (optional, method) readings 1.1.1 to 1.1.5 and 3.1.1 to 3.1.6: C1.1's clause 1 as the Societal Poverty Line
headcount's reduction from 2005 to the latest survey, a design clearing only on a stated floor at the line, clause 2
short wherever the base reduction is below 85%; C3.1 on the 2020 record, clause 2 counting every D.62 benefit,
legislated or automatic; out of reach for a mechanism that governs no household income or pays no benefit. 74.3
(corrections) Doughnut Economics' C1.1 and C3.1 and Qatar's C3.1, 0.5 to 0.0, each flagged toward 0.5; no tier
changes. 74.4 (corrections, no verdict effect) the clause statuses the record's section 5 lists, and Centrally
Planned Socialism's C3.1 reconciled to the prior's 0.5, flagged toward 0.0. 74.5 (correction, no verdict effect)
Nordic Social Democracy's C1.1: clauses 1 and 2 short, part (b3)'s flag toward 1.0 withdrawn, verdict 0.5. 74.6
(optional, tooling) `evidence_cache_s74.py`, `blind_s74.py`, harness v44 (124 checks), `README.md` regenerated.

## Decided (Session 73; `NEEC_BlindReview_s73.md`, section 8)

73.1 (optional, method) readings 4.4.1 to 4.4.4 and 4.2.1 to 4.2.6: C4.4's clause 1 on V-Dem's Regimes of the World
(whether the public sector counts) and the most generous employment count, its clause 2 on V-Dem or the design's own
or unmodified host's institutions; C4.2's clause 1 over 2013 to 2023 and since 2019, its clause 2 on the unrounded Red
List Index over 2016 to 2025, its clauses 3 and 4 on Fanning et al. (2022) and O'Neill et al. (2018); a mechanism that
governs none of a criterion's quantities holds at 0.5. 73.2 (corrections) C4.4: FALC, Islamic Finance, Stakeholder
Capitalism and UBI 0.0 to 0.5, each flagged toward 0.0. 73.3 (corrections) C4.2: China, Islamic Finance and Sovereign
Wealth Fund Statism 0.0 to 0.5, each flagged toward 0.0; Centrally Planned Socialism 0.5 to 0.0, flagged toward 0.5;
Sovereign Wealth Fund Statism's tier rises to Potentially Adequate once applied (ledger D56 for the owner, default
apply). 73.4 (corrections, no verdict effect) the clause statuses the record's section 5 lists, and three blind
verdicts reconciled to the prior's (Doughnut Economics' C4.4, Singapore's C4.4 and C4.2), each flagged toward 0.5.
73.5 (optional, tooling) `evidence_cache_s73.py`, `blind_s73.py`, harness v43 (122 checks), `README.md` regenerated.

## Decided (Session 72; `NEEC_BlindReview_s72.md`, section 8)

72.1 (the owner's, = ledger D55, confirmed in the ledger before Session 72 read it) Session 71's five verdict changes
are applied at S61 as read; consequence: once applied, Participatory Economics stands alone first at 16.5 on the 29
(15.0 on the 26), CCO-PTF-CIP-SZH second at 16.0; no tier changes. Under the delegation (decision 57.2); none changes a
CCO-PTF-CIP-SZH verdict; all are applied at S61, not here: 72.2 (optional, method) readings 4.1.1 to 4.1.4 (record,
section 4). 72.3 (correction) Libertarian Minarchism C4.1 0.0 to 0.5, flagged toward 0.0 (its programme states a
no-debt rule, "Government should not incur debt, which burdens future generations"). 72.4 (correction) Stakeholder
Capitalism C4.1 0.0 to 0.5, flagged toward 0.0 (read on the host economy's figures, whose net saving is positive, as
the prior read Status Quo). 72.5 (correction, no verdict effect) 8 part (2.11) units' clause statuses and the 8 part
(b6) designs on v2.0's two clauses; Qatar's flag on the debt's path; Singapore's and Degrowth's flags toward 1.0
lapse. 72.6 (optional, tooling) `blind_s72.py`, `evidence_cache_s72.py`, harness v42 (120 checks), `README.md`
regenerated.

## Decided (Session 71; `NEEC_BlindReview_s71.md`, section 8)

Under the delegation (decision 57.2); none changes a CCO-PTF-CIP-SZH verdict; all are applied at S61, not here. 71.1
(optional, method) readings 4.5.1 to 4.5.4 and 3.4.1 to 3.4.5 (record, section 4). 71.2 to 71.6 (corrections, from
the blind re-read): Participatory Economics C4.5 0.5 to 1.0 (flagged toward 0.5; its own literature gives an
allowance to people who do not want to work, Hahnel and Wright, 2016); Stakeholder Capitalism C4.5 0.5 to 0.0
(flagged toward 0.5; better terms in some firms are what the requirement excludes); Singapore C4.5 0.0 to 0.5
(flagged toward 0.0; HDB removes the private landlord for 77.2% of resident households); FALC C3.4 0.5 to 0.0
(flagged toward 0.5; no procedure for adjusting its rules); Libertarian Minarchism C3.4 0.0 to 0.5 (flagged toward
0.0; independent courts clear v2.0's contestability clause, so 0.0 cannot hold). 71.7 (procedural) the reconciliation
rule: China, Doughnut Economics and Sovereign Wealth Fund Statism hold at 0.0 on C4.5, each newly flagged toward 0.5.
71.8 (correction, no verdict effect) 17 units' clause statuses. 71.9 (optional, tooling) `blind_s71.py`,
`evidence_cache_s71.py`, harness v41 (118 checks), `README.md` regenerated. The owner confirmed all five as read
(ledger D55; decision 72.1).

## Decided (Session 69; ledger D52 to D54, D38)

All owner's decisions, confirmed in the ledger (`ArtifactData`, `projects/neec`) before this session read it. 69.1 (=
D52, D53) before the Report and Paper v2.0 (stage 4), every unit a Sonnet 5.5 session read in Sessions 63 to 65 is
re-read in an Opus 5.5 session, blind to the earlier reading: the session reads the v2.0 clauses and the cached
sources first, records its own reading, then is shown the Sonnet reading, and the pair is recorded as agree or
revise. Changes are applied by generator (never by hand); a change to CCO-PTF-CIP-SZH's units waits for the owner
(decision 57.2). 69.2 (= D54) the 8 C4.1 design units and 10 C2.5 units that still carry a pre-v2.0 clause list
(Handoff 68, section 3, item 1) are re-read on v2.0's clauses in the same pass. 69.3 the ledger moved to
`https://claude.ai/artifact/F1hceP6XEfPQ1pf6Sw1Ki8` (`ArtifactData`, doc `projects/neec`, steps/decisions/issues with
`sel`/`conf`/`links`); `CLAUDE.md`'s "The ledger" section rewritten for it, replacing the pick/confirmed/glossary
scheme of the superseded artifact. 69.4 (= D38; resolves the paused item S57-3.3) CCO-PTF-CIP-SZH's other eight
simulation units: a blind-review score that moves CCO up is applied; one that would flag it down is held, for the
site's push-back feature once ready. 69.5 (optional) `blind_review.py` built (the blind re-read's shared module on
`pass_common.py`: `blind_view`, `compare_unit`, `compare_group`, `record_table`); harness v39, 115 checks
(`blind_review.py --selftest`); `README.md` regenerated (114 to 115 checks).

## Decided (Session 68; `NEEC_Project_Handoff_68.md`, section 2)

All optional records; no score changes. 68.1 per-system evidence reports, generated (`build_evidence.py`, `evidence/`), the owner's request of
2026-10-17. 68.2 the site's system pages and systems index link them (`build_site.py`; `docs/` rebuilt). 68.3 a unit whose clause list differs in
length from v2.0's (18: C2.5 ten, C4.1 eight) is shown as recorded under a caption, without v2.0's clause text.

## Decided (Session 67; `NEEC_Project_Handoff_67.md`, section 2)

All optional records. 67.1 d42 to d49 confirmed by the owner as recorded. 67.2 the owner's d50 "Something else" (message of 2026-10-16): Pro ends, Chat
(free) continues, drafts land by decision d7's path. 67.3 d51: the queued s6 and s7 are dropped. 67.4 d38 stays paused; the listing for the owner is
`NEEC_CCO_Paused_Readings_s67.md`.

## Decided (Session 65, under the delegation; `NEEC_Rescoring_s65.md`)

All delegated and optional (may be reversed) except the corrections marked. 65.1 the nine remaining criteria are read in one script
and one record on the rules of groups 2.2 to 2.10 (procedural). 65.2 C2.1, C2.4, C2.3 are held at their published scores without
re-measuring the indicators, because a 1.0 needs a clause no unit shows (d47). 65.3 the 69 new units are scored: configured economies
on cached series (Freedom House, Penn World Table 10.01, WJP 6.2), designs 0.5 on the bands' own wording, a mechanism's clause outside
its reach 0.5 at most (D28(c)), China C2.6 and the planned economy 0.0 (d48). 65.4 stage 3's generator writes three v2 files without
touching the files the pass was computed against. 65.5 corrections: Status Quo C4.1 and C4.4 0.0 to 0.5, Qatar C4.1 0.5 to 1.0,
Participatory Economics C4.5 0.0 to 0.5, Integral C3.4 1.0 to 0.5 (d44 to d46). 65.6 the publish gate is left for the owner (d49): an
auto-mode classifier refused the config change, which is consistent with decision 49.1.

## Decided (Session 64, under the delegation; `NEEC_Rescoring_s64.md`, section 3)

From the owner (ledger, read at the start; recorded first): **64.7** d39, d40 and d41 answered "Accept" with their defaults
(2026-10-15): decisions 63.1 to 63.4 stand as owner-confirmed (clause 2 counts any increase; Status Quo's C3.1 is 0.5; Qatar
and Doughnut Economics held at 0.5, flagged toward 0.0); no score changes. d38 still paused. Under the delegation: **64.1** a method choice: C4.2's clause 1 is the
compound annual rate of consumption-based CO2 on the Global Carbon Budget's accounts, read on three windows (2019 to 2023,
2013 to 2023, 2007 to 2023) and short only where every window falls short; clause 2 is the Red List Index over 2015 to
2025 at its two decimals (ledger d42). **64.2** a method choice: 0.0 and 0.5 on C4.2 are drawn by protocol 2.1's three
conditions read on the measure, as 61.1 did for C4.3; a mechanism bearing on the criterion without fixing its direction is
0.5 with a flag. **64.3** the four configured economies' 0.0s held (Status Quo, China, Singapore, Qatar); the published
flags toward 0.5 for China and Singapore kept. **64.4** Nordic Social Democracy held at 0.5: clause 2 cleared, clause 1
short (ledger d43). **64.5** the seven designs and mechanisms at 0.5 held; Market Socialism, Universal Basic Income and
Centrally Planned Socialism flagged toward 0.0. **64.6** Libertarian Minarchism, Stakeholder Capitalism, Islamic Finance and
Sovereign Wealth Fund Statism held at 0.0; the last flagged toward 0.5 (ledger d43). No score changes. Two flags could
change a tier (Market Socialism toward 0.0; Sovereign Wealth Fund Statism toward 0.5). Session 64 ran on Sonnet 5.5, not
the routed Opus 5.5 at high (disclosed in the record's section 8).

## Decided (Session 63, under the delegation; `NEEC_Rescoring_s63.md`, section 3)

No owner's answer was waiting (d38 still paused). **63.1** a method choice: C3.1's clause 2 counts any increase in
household benefits against the fall in real GDP, legislated or automatic (automatism is tested by clause 1); clause 3 is
the ILO's SDG 1.3.1 estimate read through the UN SDG API; the United States' D.62 is proxied by the BEA's government
social benefits to persons (ledger d39). **63.2** Status Quo's C3.1 0.0 → 0.5 (a correction; flagged toward 0.0; d40).
**63.3** China, Singapore and Qatar held at 0.5 (coverage 75.6%, 100% and 4.1%); Qatar flagged toward 0.0 (d41). **63.4**
eleven designs' and mechanisms' units held at 0.5, Doughnut Economics flagged toward 0.0 (d41). **63.5** Libertarian
Minarchism held at 0.0 (the only 0.0 now). Ostrom-style commons' scope scenario kept as published (reading 3.6). No flag
could change a tier. Session 63 ran on Sonnet 5.5, not the routed Opus 5.5 at high (disclosed in the record's section 8).

## Decided (Session 61, under the delegation; `NEEC_Rescoring_s61.md`, section 3)

No owner's answer was waiting (d38 still paused). **61.1** a method choice: 0.0 and 0.5 on C4.3 are drawn by protocol
2.1's three conditions read on the measure: no mechanism bearing on a gap between groups (group-directed, or a flow whose
form narrows percentage gaps); the system excludes the concern (its logic rules out correction, or it allocates to the
most advantaged group); or, on a long series, a gap far above 20% that does not narrow with no pathway in the system's
own logic. **61.2** Status Quo's C4.3 0.5 → 0.0 (a correction, on Census Table H-5; flagged toward 0.5). **61.3** the
designs' and mechanisms' units held (11 at 0.5, LM at 0.0); published flags' 1.0 sides lapse (GEO, MC, SWF, UBS); their
0.0 sides kept (GEO, MC, SWF, IF, OS); Stakeholder Capitalism flagged toward 0.0. **61.4** Integral's 0.5 held on its
white paper (protected-category adjustments and equity-drift review; no gap projected). **61.5** the gender and wealth
axes not read on a survey (another axis decides each clause read). Singapore holds at 0.5 with both clauses short and
its flag toward 0.0 kept (reading 3.4); China and Qatar hold at 0.0 (reading 3.5); two kept flags could change a tier
(GEO, IF toward 0.0).

## Decided (Session 60, under the delegation; `NEEC_Rescoring_s60.md`, section 3)

No owner's answer was waiting (d38 still paused). **60.1** a method choice: C1.4's clauses are levels in each of three
displacement scenarios on the measure v2.0 names, shown only by a model of the scenarios; a rationale's judgement of what
a system "can maintain" is not an estimate; final consumption expenditure includes general government's, so in-kind
provision counts toward demand. **60.2** Universal Basic Income's C1.4 1.0 → 0.5 (a correction: silence is not
clearance, as for FALC, PE and CCO). **60.3** the fourteen 0.5s held (Universal Basic Services' demand-side finding not
borne out on the measure; Qatar's buffer covers part of the population). **60.4** the five 0.0s held; Status Quo and
Stakeholder Capitalism flagged toward 0.5 and Singapore toward 0.0 on an open peer question (a time-limited jobseeker
payment counted as a buffer for Singapore and not for the United States); no flag could change a tier. **60.5**
Integral's 0.5 held on its white paper (essentials accessible "regardless of age or ability", but access "emerges from
participation"; no model of the scenarios). Islamic Finance's and Ostrom's published flags kept.

## Decided (Session 58; `NEEC_Rescoring_s58.md`, section 3)

From the owner (ledger, 2026-10-15): **58.1** d37 answered with the owner's own option: "Keep CCO at one until an
empirical study shows that it doesn't hold up in real world data"; decision 57.7 is reversed and CCO-PTF-CIP-SZH's C3.2
is 1.0, applied as part "58.1" (`owner_s58.py`), flagged toward 0.5 on group 2.5's reading; **58.2** d38 paused: "wait
until all the CCO readings are in and I'll push back on some of them all at once". Under the delegation (decision 57.2;
no CCO-PTF-CIP-SZH unit read): **58.3** a method choice, C5.2's scope applied (a deployment resting on a seizure of power
by force is not a precedent; staged needs four dated stages, a stalled deployment is short; rapid counts the
deployment's own span to operation, and a deployment that collapsed shows the pace only; 0.5 against 0.0 under
protocol 2.1 and decision 53.2); **58.4** Integral's C5.2 0.0 → 0.5 (a correction, read on the design's white paper;
flagged toward 0.0); **58.5** Sovereign Wealth Fund Statism's C5.2 0.5 → 1.0 (a correction; flagged toward 0.5);
**58.6** Centrally Planned Socialism's (flagged toward 0.5) and Fully Automated Luxury Communism's 0.0 held; **58.7** the
other twelve held at 0.5 (Georgism's staged clause now short; Mutual Credit's and Ostrom's register flags toward 0.0
kept); **58.8** tooling: an owner's decision that changes a score is applied as a part of the pass of its own.

## Decided (Session 57; `NEEC_Rescoring_s57.md`, section 3)

From the owner (2026-10-14): **57.1** the ledger's answers: the default confirmed for d1 to d16 (W1 to W10, 48.3, 49.2,
49.3, 49.5, 49.8, 49.9, 50.2, 50.4, 50.5), d18, d23, d25, d27, d28, d30, d31 and d32 to d36, each now settled for v2.0;
the CCO-PTF-CIP-SZH items d17, d19 to d22, d24, d26 and d29 taken up by 57.3 and group 2.5 (S50-3.4's C5.2 stays 0.5
with its flag: its reopening condition is a deployment, which no simulation meets). **57.2** a standing rule: score
changes for entries other than CCO-PTF-CIP-SZH need no owner confirmation; they are decided under the delegation and
listed here; CCO-PTF-CIP-SZH's score changes still go to the ledger. **57.3** read the overhauled simulation now
(supersedes 52.9 and d26's "in version 2.1"); a later version is read when the owner releases it for scoring; Paper
v2.0 states the version read and that the simulation is still being revised. **57.4** the owner's note on C1.3's tenure
read: the design's tenure forms are features the model does not yet carry; passed to the simulation's maintainers.
Under the delegation: **57.5** the pin to `d10ed6e`; **57.6** a clause clearing only at a backing share the design does
not state is not shown, both ends reported (stands for the design's units other than C3.2, which 58.1 decides);
**57.7** CCO-PTF-CIP-SZH's C3.2 1.0 → 0.5 (reversed by the owner, 58.1); **57.8** C3.4's adjustment run repeated on a
collapse test fixed before the run (clause 4 short, flagged toward 1.0); **57.9** the other seven units held; **57.10**
the shared module and the triage name a shared first place.

## Decided (Session 56, under the delegation; `NEEC_Rescoring_s56.md`)

56.1 the reading of C3.5's clauses on v2.0's indicators (clause 1 from a dated record the scoring document names;
clause 3 the audit office's own rate on its stated basis, 70% clearing; clause 4 the IMF's total implicit subsidies,
2022, cleared under 10% of GDP; two alternatives carried in flags); 56.2 Libertarian Minarchism's C3.5 0.0 → 0.5 (a
correction); 56.3 Nordic Social Democracy's and Stakeholder Capitalism's 0.0 → 0.5 on the named indicators, Status
Quo's 0.5 held; 56.4 Universal Basic Services' 0.5 → 0.0 (a correction), Universal Basic Income's and MMT + Job
Guarantee's 0.0 held; 56.5 China's 0.0 held, Qatar's 0.0 → 0.5, Singapore's 0.5 held. Carried into the criteria record
at its next amendment, with 54.1 to 54.3, 53.1 to 53.3, 52.11 and 52.12.

## Decided (Session 54, under the delegation; `NEEC_Rescoring_s54.md`)

54.1 the reading of C1.3's two clauses (a 5-year rate, or a lower bound from the channels of displacement closed; costs
of households at 80% of the median as a class, renters at market prices included; a design's description is not a
projection); 54.2 the design's C1.3 on its published model (the engine models no housing tenure; its distress proxy is
read as not shown, not short; the population is the whole society, not Public Trust Housing's fifth); 54.3 Centrally
Planned Socialism's C1.3 holds at 1.0 on a bound from the late-Soviet record, flagged toward 0.5. Carried into the
criteria record at its next amendment, with 53.1 to 53.3, 52.11 and 52.12.

## Decided (Session 53, under the delegation; `NEEC_Rescoring_s53.md`)

53.1 the reading of C1.2a's clause (70% of participants each reach the figure; the engaged-participants reading
flagged); 53.2 the form for class M units below 1.0 (0.0 only on a stated whole-criterion reason under protocol 2.1);
53.3 two corrections (Libertarian Minarchism's C1.2a 0.0 → 0.5; MMT + Job Guarantee's 0.5 → 0.0). Carried into the
criteria record at its next amendment, with 52.11 and 52.12.

## Decided (Session 52; the record's decisions 52.1 to 52.10)

Applied or adopted: W1 model routing, W2 shared pass module (built), W3 this file and self-contained handoffs, W4
checkpoints, W5 evidence cache (to build), W6 consequence triage (built), W7 Report Part I from rationales, W8 pin frozen
at `5a7a7b1` for v2.0, W9 landing by pull request, W10 chat path.

## Awaiting the owner

Session 88 added: the answer on C3.2 (top of this file; ledger I4) and the review of Paper v2.0 with the Report drafts (ledger I3).

Session 84 added: **ledger I13** (three Nordic Social Democracy readings carry unfilled template fields; fixed by generator
in S43, nothing for the owner to decide) and **S73** (the Report's front matter and Part II, a step the plan lacked); it
asks the owner to **review the Report v2.0 Part I draft** (`NEEC_Report_v2_0_Part_I.md`) and to note that, on the readings
alone, CCO-PTF-PTH-SZH-CIP stands fifth (`NEEC_OwnerItems_s84.md`, section 5), which the Paper must state. The owner's
answers to D66 to D69 are recorded (decisions 84.1, 84.2, 84.5, 84.7); D65 is superseded by D67; I12's item 1 is read
(84.4) and items 2 and 3 go to S44 (84.6), so I12 is ready to confirm once S44 states them.
Session 83 added: **ledger D65** (CCO-PTF-CIP-SZH's C2.2 and C5.3: the adjudication reads both 0.5; held at 1.0 under
decision 69.4 unless you apply them), **D66** (Degrowth's and Participatory Economics' C3.4: decision 79.4's condition is not
shown for them; kept at 1.0 unless you return them to 0.5), **I12** (three consistency items outside the adjudication's scope)
and **I9 ready to confirm** (both items ticked, decision 83.10). The owner confirmed D63, D64 and I11 (decisions 83.1 to 83.3).
Session 82 added: **ledger D64** (how the comparison reads five points the pre-registration leaves open, decision 82.1; default as the script's header); confirmed.
Session 81 added: **ledger I11 and D63** (Jev's gap). Jev rejects 105 of the 294 source-pack units with `max_tokens_exceeded`;
D63 asks what to do (default: diagnose with one test call per failing criterion, then rerun those units as a reported
deviation, since the pre-registration is silent on a rejected Jev request). Needed from the owner: a one-off Jev test, or the
word that Jev is reported on the 189 units it answered. S66 is done (the owner launched the run on NVIDIA's API, decision 81.1).
Until D63 is answered the workflow retries the 105 units every 4 hours at no cost; the owner may disable the schedule.
Session 80 added: **ledger S66 rewritten** (the owner's setup, now: give the Claude GitHub App access to
`compassionism-sim-results`; add an `OPENROUTER_API_KEY` secret there; optionally buy $10 of OpenRouter credit, which
lifts the free models' cap from 50 to 1,000 calls a day; `TYPESAFE_API_KEY` is already set and works) and **D61** (the
reader model; default `nvidia/nemotron-3-ultra-550b-a55b:free`). The owner confirmed D58 to D60 (decision 80.1).
Session 79 added: ledger **D58** and **D59** (the owner's decisions 79.1 to 79.4, answered in the session; confirm in the
ledger), **D60** (the outside review's scope and whether it may search; default: all 667 units in priority order, closed to
the source packs), and step **S66**, the owner's setup before Session 80 (a free-tier API key and the TypeSafe key as secrets in the
results repository, network access). Open since Session 71 (work goes ahead on the default unless the owner changes it): **ledger I9**, two consistency
items outside stage 3b's scope (Next work, open item (e)). Sessions 72, 74, 76, 77 and 78 added nothing for the owner; Session 73's ledger D56 was confirmed (decision 74.1) and Session 75's
ledger D57 (decision 76.1). Ledger I7's
second item ("You review it", the Nordic finding) is the owner's; Session 74 read the finding (decision 74.5). Before
this, the owner had answered every item recorded here, most recently in the ledger directly (decisions 57.1, 58.1,
58.2, 67.1, 69.1 to 69.4, 72.1, 74.1, 76.1). Under decision 57.2 only CCO-PTF-CIP-SZH's score changes wait on the owner, now under decision
69.4/D38's rule (a rise is applied, a fall is held); other entries' changes are decided under the delegation. Nothing
is open: S57-3.3 (ledger D38, formerly paused, decision 58.2) was answered (decision 69.4); the question of whether the
eight C4.1 design units should be re-read on v2.0's clauses (Handoff 68, section 3, item 1) was answered yes (decision
69.2/D54), along with the 10 C2.5 units on the same pre-v2.0 four-clause list.

| ID | Item | Recorded in | Ledger | Answered |
|---|---|---|---|---|
| S57-3.3 | CCO-PTF-CIP-SZH's other eight simulation units hold on v5.6.0 (C1.2a and C3.4 flagged toward 1.0; C3.4's clause 4 now short) | `NEEC_Rescoring_s57.md` 3.3 to 3.12 | D38 | 69.4: rises applied, falls held, for the site's push-back feature |
| — | Re-read the 8 C4.1 and 10 C2.5 pre-v2.0-clause units on v2.0's clauses? | Handoff 68, section 3, item 1 | D54 | 69.2: yes, in the blind-review pass (sessions 72, 75) |
| S71-6 | Apply Session 71's five verdict changes at S61 (Participatory Economics alone first)? | `NEEC_BlindReview_s71.md` 6 to 8 | D55 | 72.1: apply all five as read |
| S71-9 | Libertarian Minarchism and Centrally Planned Socialism on C4.5; C3.4's clause 3 for 16 units | `NEEC_BlindReview_s71.md` 9 | I9 | 83.10: settled; confirm in the ledger |
| S83-6a | CCO-PTF-CIP-SZH C2.2 and C5.3 read 0.5 (held at 1.0 under 69.4) | `NEEC_Adjudication_s83.md` 6 | D65, D67 | 84.2: apply both at 0.5 (D67 supersedes D65) |
| S83-6b | Degrowth and Participatory Economics C3.4: decision 79.4's condition not shown | `NEEC_Adjudication_s83.md` 6 | D66 | 84.1: return both to 0.5 |
| S83-9 | PE C1.2b; C2.2's means-tested floors; C2.1's measure | `NEEC_Adjudication_s83.md` 9 | I12 | 84.4 (item 1, 0.5); 84.6 (items 2 and 3 to S44) |
| S84-name | Rename the entry; OEIAS a 24th entry | `NEEC_OwnerItems_s84.md` 7 | D68 | 84.5: CCO-PTF-PTH-SZH-CIP |
| S84-v21 | When OEIAS joins; Claude's system | `NEEC_OwnerItems_s84.md` 7 | D69 | 84.7: v2.1, with Claude's system as the 25th |
| S84-tmpl | Unfilled template fields in three NSD readings | `NEEC_OwnerItems_s84.md` 7 (84.10) | I13 | open: fixed by generator in S43 |
| S73-6 | Apply Session 73's eight verdict changes at S61 (Sovereign Wealth Fund Statism to Potentially Adequate)? | `NEEC_BlindReview_s73.md` 6 to 8 | D56 | 74.1: apply all eight as read |
| S75-9 | Apply Session 75's six C2.5 verdict changes at S61 (Universal Basic Income to Partially Adequate)? | `NEEC_BlindReview_s75.md` 6 to 9 | D57 | 76.1: apply all six as read |
| S74-7 | The Nordic finding: Nordic Social Democracy's C1.1 (clause 1 short, verdict 0.5 unchanged) | `NEEC_BlindReview_s74.md` 7 | I7 | the owner's review (item 2) |

S57-3.9 (ledger d37 of the superseded artifact) was answered: the owner kept C3.2 at 1.0 (decision 58.1). S63-3.1,
S63-3.2 and S63-3.4 (d39 to d41) were answered: accepted as recorded (decision 64.7).

**The ledger.** Every open item above is also a step, decision or issue in the owner's Project ledger
(https://claude.ai/artifact/F1hceP6XEfPQ1pf6Sw1Ki8, `ArtifactData` doc `projects/neec`; its id, `S`/`D`/`I` plus a
number, is in the Ledger column), written in plain words with a default option first, the others after it, and `why`
linking to the extended description in the record. Ledger rule for sessions: `CLAUDE.md`, "The ledger", with decision
57.2. The project's earlier, superseded ledger artifact (`claude.ai/artifact/KMdxWQ5KAefQVFxQA236pV`) used `d<n>` ids
and a `pick`/`confirmed`/glossary scheme; a `d<n>` cited above in an older record is that artifact's, not the current
one's `D<n>`.

Method choices Sessions 52 to 77 made that the criteria record does not yet carry (optional, not corrections; carried
into the record at its next amendment): 53.1, 53.2, 54.1 to 54.3, 56.1, 56.3, 56.5, 57.6, 57.8, 58.3, 58.8, 60.1, 60.3
to 60.5, 61.1, 61.3 to 61.5, 63.1, 63.3 to 63.5, 64.1 to 64.6, 71.1, 72.2, 73.1, 74.2, 75.1, 76.2, 77.1, 77.2 (decisions 53.3, 56.2, 56.4, 57.7, 58.4, 58.5, 60.2, 61.2 and 63.2 are corrections), 52.11, the design of `pass_common.py`; 52.12, the triage's reach assumptions and ordering
key (Handoff 52, section 4).

## Model routing (decision 52.4)

Opus 5.5 at high for judgment groups (class M re-reads, class I readings, the Report and Paper), xhigh only for groups
whose readings are contested; Sonnet 5.5 for mechanical sessions (the evidence cache, the stage 3 generator, the
site, the PDF, harness repairs). Judgment stays with Opus because the harness catches mechanical errors, not
misreadings. Only the owner can set the model; the handoff names it in its first line.

## Reopening conditions (CCO-PTF-CIP-SZH's units and the simulation)

A simulation version the owner releases for scoring (decision 57.3) reopens a unit only through these. Group 2.5
evaluated them on v5.6.0: only C3.4's was met (`rescoring_s57.py`, check [3]).

- **C1.1:** the model behind the papers' 98% is published and reproduces 98%; or a version reaches a 90% reduction in
  the reference run and 85% in the Adverse Environment, on the Societal Poverty Line.
- **C1.4:** an hours-displacement lever, with poverty under 8% and aggregate demand above 85% of baseline in the 30%,
  50% and 70% scenarios.
- **C3.3:** compound scenarios: degradation under 20% on every core function in at least three of four.
- **C3.2** (1.0 by the owner's decision 58.1, flagged toward 0.5): an empirical study showing that the backing of the
  currency by creative output does not hold in real-world data. A simulation version does not reopen it.
- **C3.4** (1.0 by the owner's decision 79.3, flagged toward 0.5): reopens toward 0.5 on a run in which an adjustment
  causes a breakdown (runaway prices, a run that fails).
- **C1.2a** (1.0 by the owner's decision 79.1, flagged toward 0.5): as C3.2, an empirical study showing that the backing
  by creative output does not hold in real-world data. A simulation version does not reopen it.
- **C2.5** (1.0 by the owner's decision 79.2, flagged toward 0.5): the design's sources making a leaver worse off than a
  non-member, or attaching a condition to leaving the Basic Unit system.
- **C3.4 for Integral, Participatory Economics, Degrowth and Ostrom Commons** (1.0 by decision 79.4): an implementation
  record or a model of the design's own adjustments showing a collapse an adjustment caused.
- **C2.2 and C5.3** (1.0; read 0.5 by the adjudication of Session 83 and held under decision 69.4; ledger D65): C2.2 reopens
  on the owner's answer or on the design's sources covering every resident's basic needs; C5.3 on a computation in the
  design's sources showing viability at 30% participation that its modelling paper's 55% does not contradict.
- **C1.3** (0.5, S54-3.3; the owner's tenure note, 57.4): a version of the model with housing tenure and a housing-cost line that
  shows 88% of all agents stable over 5-year windows and housing costs at or under 30% of disposable income at 80% of
  the median, in the reference run.
- **C5.2** (0.5, flagged toward 1.0, S50-3.4): a municipal pilot of the currency or the portal, or any deployment of
  either at scale. A simulation does not reopen it.
- Handoff 43 section 9.3's reopening conditions and limitations stand for the units they name.

## Standing notes

- **Evidence reports.** `python3 build_evidence.py` rewrites `evidence/`; `--check` compares (check 113). Run it, then `python3 build_site.py`,
  after any change to the pass's parts, the v2 corpus, CSV or blocks, `criteria.json`, a scoring document or a rescoring record. The
  system pages and the harness's site check read `evidence/`.
- **Site regeneration.** Any change to the site's inputs (`criteria.json`, the corpus, the CSV, the summary blocks,
  `NEEC_Criteria_v2_s45.md`, Paper v1.4, the A.4 weighting script, the WJP extract, `.github/ISSUE_TEMPLATE/`,
  `site/`) needs the chain: `build_criteria.py` in a temporary directory with its four inputs, copy `criteria.json`
  and the capture back, `build_site.py`, `build_readme.py`, then the harness. Every amendment of the criteria record
  changes `criteria.json`'s `record_md5` and the footer of 64 `docs/` pages. Never edit `docs/` by hand (check 93).
- **Python.** The cloud container's `python3` was 3.11 to Session 55 and 3.13 in Session 56; the workflows use 3.12; the
  harness reproduces on each. A
  check's summary line is shown in the harness with `show_summary=True`.
- **PDFs in the container.** `pypdf` fails on the container's `cryptography` build; `apt-get install -y
  poppler-utils` gives `pdftotext`. It does not persist between sessions.
- **Simulation runs.** Clone `BetterToBest/compassionism-simulation` at the pin (`d10ed6e`) beside the repository and run
  `node cco_sim_v56_checks_s57.js run ../compassionism-simulation/harness.js LO HI part_LO.json` for seeds 1-125,
  126-250, 251-375 and 376-500 (side by side, about 90 minutes on four cores), then `node cco_sim_v56_checks_s57.js
  report ../compassionism-simulation/harness.js part_*.json`; output must equal `cco_sim_v56_checks_s57_output.txt` (md5
  `cd2ec0c9`). v5 runners must set the test-bed's study profile (`applyNR6()`, `tbSetG(TB_PROFILE_G)`) before any run, or
  the programme rows do not reproduce the release; the runner checks reproduction before any table. Earlier runners
  (`cco_simulation_checks_s51.js` and the s53, s54 ones) run on `5a7a7b1`. The harness checks captures by digest and does
  not rerun JavaScript.
- **Jev.** Runs go through the owner's Composio connection (a claude.ai chat, or a cloud session with the connector
  attached). Pin the model in every request (`jev-1.13.0`); transcribe responses into a recorded file a script
  checks with no network call. A direct API call would need a TypeSafe key set by the owner as an environment
  secret, never committed. Optional; it changes no score.
- **Network.** Evidence work reads github.com, bettertobest.github.io, the World Bank, IMF, OECD, Eurostat, Freedom
  House, V-Dem, the WJP and similar hosts; without that access it can be recorded but not done. Session 70 found this
  session's own environment started with network access denied to everything but github.com (the cloud environment's
  own policy, not a host refusing the container); the owner broadened it mid-session (the environment's settings,
  title-bar menu -> Edit -> Network access) after being asked, and every host used since then answered normally.
  **A session whose task needs outside sources should check its own access early** (e.g. `curl` a couple of the hosts
  above) rather than assume a prior session's access carries over to a new one.
- **Sources not in the repository** are identified in the record by name and md5 wherever a figure depends on them;
  every figure used is held in that session's script.
- **Workflow files** change only through the owner. `land-session.yml` requests a Pages build after each landing.
- **The Research Hub** is outside this repository; changes there are the owner's. Its roadmap (national launch in
  year 2) and its modelling paper (municipal pilots first) describe different staged pathways (Handoff 50).
- **Version 1** remains on the original Google Site; the owner has been asked to mark its scores as superseded (on
  the v1 home and report pages, the Medium article and the public visual-suite artifact) and to point the Research
  Hub's comparison entry at the v2 site. Whether that is done is not recorded here.
- **The simulation (decision 57.3).** Version 2.0 reads v5.6.0 for CCO-PTF-CIP-SZH's units. Its results turn on the
  backing share, which the design does not state; the pass reads both ends (57.6). The owner notes the simulation still
  has limitations and will be updated again: a later version is read when the owner releases it for scoring, through the
  reopening conditions above. Paper v2.0 states the version read, that the simulation is still being revised, and that
  the owner maintains both the design and the model. The record's section 8 lists what the units would need from the
  model.
- **Ties.** On the published provisional scores first place is shared by CCO-PTF-CIP-SZH and Participatory Economics
  (16.0 on the 29); since S61's generator applied Session 71's readings (confirmed, decision 72.1; Session 78), Participatory
  Economics is alone first (16.5), its C4.5 flag toward 0.5 the one call that would restore the tie; Sessions 72's to 77's changes do not move it. Earlier: first place was shared after group 2.9, by CCO-PTF-CIP-SZH and Integral at 14.5; `pass_common.py` and
  `triage_s52.py` name a shared first place as shared (57.10). The triage's "could change none" screen reads an entry's
  own rank, so with a tie it can list a unit that decides who is first (Next work, item 4).
- **The shared pass module and the triage.** `python3 pass_common.py --selftest` reproduces group 2.1's tables from the
  parts before it; a new group is added to `PARTS` there, and the harness's S52 checks must then be given the group's
  files (v29 does this through `S54_FILES`; v35 through `S63_FILES`). An owner's decision that changes a score is
  applied as a part of its own (decision 58.8): `owner_s58.py` holds part "58.1"'s one unit, and the next group's
  script checks it. `python3 triage_s52.py` prints the
  consequence triage on the state through the last part (since Session 53 it reads the state from `PARTS` and holds no
  count of its own); after a group lands, replace `triage_s52_output.txt` and recapture the harness.
- **Wealth data used by group 2.2** (not in the repository; figures held in `rescoring_s53.py`): the Survey of Consumer
  Finances 2025 extract (`scfp2025excel.zip`, md5 c938318c; 2025 dollars; released 2026-10-09), Statistics Norway's
  2024 household wealth tables (10318, 10315), and World Bank WDI series retrieved 2026-10-14. The BLS API refused
  requests (its daily limit); FRED served CPI-U over HTTP/1.1 (`curl --http1.1`).
- **Sources used by group 2.3** (not in the repository; figures held in `rescoring_s54.py`): Childress, Kutuzov and
  Haase, *A Decade of Housing Reform in Russia* (Land Tenure Center, 2001; md5 babfbd70, from minds.wisc.edu); the IMF,
  World Bank, OECD and EBRD *Study of the Soviet Economy* (1991), chapter V.9, whose text refused retrieval (the census
  shares are quoted from the publisher's catalogue); JCHS's *State of the Nation's Housing 2025* via NLIHC's summary;
  Census P60-282; Eviction Lab's 2022 update. A new simulation runner, `cco_c13_checks_s54.js`, captured
  (`cco_c13_checks_s54_output.txt`, md5 30d131f0), runs in under a minute.
- **Sources used by group 2.6** (not in the repository; figures held in `rescoring_s58.py`, read 2026-10-15): Integral's
  *Technical White Paper v0.1* (integralcollective.io, December 2025, 345 pages; PDF md5 a6defc9a; `pdftotext` reads
  it), section 11, and the project's site (four communities registered, its Phase 1); NBIM's *The history* and the
  Norwegian Ministry of Finance's fiscal policy framework page; Timor-Leste's Petroleum Fund Law No. 9/2005, the Fund's
  2008 annual report and La'o Hamutuk's consultation notice (through search summaries); Norad's 2007 review of its
  Timor-Leste petroleum assistance; RSIS commentary CO18026 (2018); the NBER Digest's summary of Baker, Gruber and
  Milligan on Quebec's childcare; the ACT Treasury's tax reform page and The Canberra Times of 3 July 2026 (the Pegasus
  Economics review); Isaac and Franke on the Kerala campaign (publisher's summary). The P2P Foundation wiki refused the
  container (HTTP 403).
- **Sources used by group 2.9** (cached in `evidence_cache/C3.1/` by Sessions 62 and 63, digests held in
  `rescoring_s63.py` and `evidence_cache_s63.py`): the BEA's series A063RC1A027NBEA, GDPCA and A063RC1 and the Department
  of Labor's ICSA, through FRED (`fred.stlouisfed.org/graph/fredgraph.csv?id=...`, reachable; the daily fetch once
  returned HTTP 000 and worked on retry); the ILO's SDG indicator 1.3.1 (series SI_COV_BENFTS) through
  `unstats.un.org/sdgapi/v1/sdg/Series/Data`, reachable where the ILO's own pages are HTTP 403; the CARES Act's dates from
  Wikipedia's API (HTTP 429 without a user agent, and again on a second fetch; the lead is cached as written). Not
  cached: the IMF's fiscal-measures database (script-rendered), any D.62 series outside the United States.
- **Sources used by group 2.8** (cached in `evidence_cache/C4.3/` by Session 61, digests held in `rescoring_s61.py`):
  the Census Bureau's CPS ASEC Table H-5 (xlsx md5 9086455a; seven series extracted), Singapore's General Household
  Survey 2025, Table 6.1 (PDF md5 051185ee, from singstat.gov.sg/files/), and five passages of Integral's white paper
  v0.1. Not cached: MOE's parliamentary reply of 7 May 2026 on the Tertiary Tuition Fee Subsidy, Executive Order 14173,
  and Qatar's 2012/13 household survey through press reports (psa.gov.qa did not answer). singstat.gov.sg's older
  `-/media/files/` links return 404; the Straits Times' static host does not resolve.
- **Sources used by group 2.7** (cached in `evidence_cache/C1.4/`; Session 59's by `evidence_cache_s59.py --fetch`, two
  added by Session 60 and held by digest in `rescoring_s60.py`): the World Bank's PIP methodology page, the WDI pages for
  final consumption expenditure (current and constant US$), the WDI source note for NE.CON.TOTL.KD (from
  api.worldbank.org), and five passages of Integral's white paper v0.1 (PDF md5 a6defc9a). The OECD national accounts
  page refused the container (HTTP 403). `evidence_cache_s59.py`'s check [2] now reports a failure, as expected once the
  group is read; it is not a harness check.
- **Figures used by group 2.5** (held in `rescoring_s57.py`): CPI-U annual averages 255.657 (2019) and 321.943 (2025;
  BLS, as the simulation's sources cite it; FRED's annual series omits 2025 for October 2025's missing month, and the 11
  published months average to it); the v5.6 release's published figures (`data/releases/v5.6.json` at `d10ed6e`).
- **Sources used by group 2.4** (cached in `evidence_cache/C3.5/` by `rescoring_s56.py --fetch`, digests held in the
  script): the IMF Fossil Fuel Subsidies Data 2023 update, country rows from the IMF Climate Change Indicators
  Dashboard's ArcGIS service (climatedata.imf.org serves the dataset; imf.org's own download link was not found); GAO's
  fiscal 2024 rate through Government Executive (gao.gov and files.gao.gov refuse the container, HTTP 403); China's
  audit rectification reports through Xinhua and China Daily (audit.gov.cn does not answer); Riksrevisionen's 2020 annual
  report on riksdagen.se. Singapore's AGO refuses (403) and Qatar's State Audit Bureau does not answer.
- **Class D count.** Earlier files say "25 units at 0.5" for class D; after decision 48.3 moved C4.4 to class M the
  count is 18 at 0.5 (C2.5 and C4.5), with 12 more at 0.0 that class D could also raise (`triage_s52_output.txt`).
