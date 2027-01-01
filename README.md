# NEEC: Normative Economic Evaluation Criteria

NEEC compares economic systems on one fixed set of normative criteria, so that systems as different as
Nordic social democracy, Georgism and state capitalism can be set side by side, with every score traceable
to stated evidence. Version 2 scores **23 systems** on **29 criteria** in five domains: Material Security,
Human Autonomy, System Resilience, Ethical Integrity and Implementation Viability.

> **Status: version 2.0, scores frozen, texts in draft.** The scores are frozen at the `s84` tag.
> [Paper v2.0](NEEC_Paper_v2_0.md) and Report v2.0 ([front matter](NEEC_Report_v2_0_Front_Matter.md),
> [Part I](NEEC_Report_v2_0_Part_I.md), [Part II](NEEC_Report_v2_0_Part_II.md)) are drafts awaiting the owner's
> review. Nothing here has been reviewed by an independent economist. Version 1 (12 systems, 25 criteria) is on the
> [original site](https://sites.google.com/view/normativeeconomicevaluation/home), with its [Paper](https://sites.google.com/view/normativeeconomicevaluation/paper) and [Report](https://sites.google.com/view/normativeeconomicevaluation/report).

## How a system is scored

Each criterion is scored 0, 0.5 or 1, and a 0 on any criterion counts as a **structural failure**. The
adequacy tier depends only on the number of structural failures, not on the total: 0 to 2 failures,
Potentially Adequate; 3 to 5, Partially Adequate; 6 or more, Structurally Inadequate. A higher total can
therefore sit in a lower tier: Ostrom-Style Commons Governance (15.0/29, 3 failures) outscores
Degrowth Economics (14.0/29, 1 failure) and sits one tier lower.

[`SCORING_PROTOCOL.md`](SCORING_PROTOCOL.md) (version 2.0-draft.9) states how each
criterion is scored and what a scoring document must contain. Close calls are recorded rather than
smoothed over: each scoring document registers the scores a reasonable scorer could set differently, in
which direction, and what they would do to the total and the tier.

## Current scores (equal weighting)

23 systems: 8 Potentially Adequate, 7 Partially Adequate,
8 Structurally Inadequate. Rank is the competition rank; `=` marks a tie.

| Rank | System | Score (of 29) | Percent | Structural failures | Adequacy tier |
|---:|---|---:|---:|---:|---|
| 1 | CCO-PTF-PTH-SZH-CIP | 16.5 | 57% | 0 | Potentially Adequate |
| 2= | Nordic Social Democracy | 15.5 | 53% | 0 | Potentially Adequate |
| 2= | Market Socialism | 15.5 | 53% | 0 | Potentially Adequate |
| 2= | Participatory Economics | 15.5 | 53% | 0 | Potentially Adequate |
| 5= | Integral | 15.0 | 52% | 2 | Potentially Adequate |
| 5= | Sovereign Wealth Fund Statism | 15.0 | 52% | 2 | Potentially Adequate |
| 5= | Ostrom-Style Commons Governance | 15.0 | 52% | 3 | Partially Adequate |
| 8= | Universal Basic Income | 14.0 | 48% | 4 | Partially Adequate |
| 8= | Degrowth Economics | 14.0 | 48% | 1 | Potentially Adequate |
| 8= | Georgism / Land Value Tax (LVT + Citizen's Dividend) | 14.0 | 48% | 2 | Potentially Adequate |
| 8= | Islamic Finance / Profit-Sharing Banking | 14.0 | 48% | 3 | Partially Adequate |
| 12= | Mutual Credit / LETS | 13.5 | 47% | 3 | Partially Adequate |
| 12= | State Capitalism / Singapore (GLC Developmental Capitalism) | 13.5 | 47% | 3 | Partially Adequate |
| 14= | Status Quo Market Capitalism | 13.0 | 45% | 6 | Structurally Inadequate |
| 14= | Universal Basic Services | 13.0 | 45% | 4 | Partially Adequate |
| 16 | MMT + Job Guarantee | 12.5 | 43% | 4 | Partially Adequate |
| 17 | Fully Automated Luxury Communism | 12.0 | 41% | 7 | Structurally Inadequate |
| 18= | Stakeholder Capitalism | 11.5 | 40% | 6 | Structurally Inadequate |
| 18= | State Capitalism / China (Party-State-Directed Market Economy) | 11.5 | 40% | 8 | Structurally Inadequate |
| 20 | State Capitalism / Qatar (Gulf Rentier-Distributive Statism) | 10.0 | 34% | 10 | Structurally Inadequate |
| 21= | Libertarian Minarchism | 9.5 | 33% | 11 | Structurally Inadequate |
| 21= | Doughnut Economics | 9.5 | 33% | 10 | Structurally Inadequate |
| 23 | Centrally Planned Socialism | 6.5 | 22% | 17 | Structurally Inadequate |

**First place rests on decisions by one of the authors.** On the readings alone, without those decisions,
CCO-PTF-PTH-SZH-CIP stands level for fifth, and Nordic Social Democracy, Market Socialism and Participatory
Economics share first place. [Paper v2.0](NEEC_Paper_v2_0.md), section 8, gives both standings.

Source: [`neec_scores_v2.csv`](neec_scores_v2.csv); the score vectors are in
[`neec_corpus_v2.json`](neec_corpus_v2.json), and every reading and source is in [`evidence/`](evidence). Tiers do not
depend on weights; [`weighting_s83.py`](weighting_s83.py) tests the ranking under four weighting schemes. A 1.0 needs
every clause of a criterion's threshold shown by an estimate. Scores change only through a recorded pass applied by
script. The version 1 scores on 26 criteria are kept in [`neec_scores.csv`](neec_scores.csv).

## Disclosure

NEEC is written by Duke Johnson and Claude (Anthropic). Duke Johnson designed CCO-PTF-PTH-SZH-CIP, one of the
scored systems, and it ranks first (16.5/29) on the scores as decided; Claude does the scoring and the
engineering. The Paper states this conflict of interest before anything else. An outside AI model read every cell
blind and agreed with 73.5% of the verdicts ([`NEEC_OutsideReview_Result_s82.md`](NEEC_OutsideReview_Result_s82.md));
Claude adjudicated the disagreements ([`NEEC_Adjudication_s83.md`](NEEC_Adjudication_s83.md)). The first blind
replication (Ostrom-style commons governance) is recorded in
[`NEEC_OstromCommons_replication_record.md`](NEEC_OstromCommons_replication_record.md).

## Reproducing every result

Requirements: Python 3.12 (standard library only) and, for three checks, Node.js.

```
python3 run_all_checks.py
```

This runs 149 checks. Each copies exactly the files one script needs into a fresh temporary
directory, runs the script there, and compares its output byte for byte with the captured copy in this
repository; negative controls confirm that the verifiers reject superseded states. The captured output of
the whole run is [`run_all_checks_output.txt`](run_all_checks_output.txt), and GitHub Actions repeats the
run on every push. A finished working session reaches `main` by the owner's merge of its pull request, after
[`harness.yml`](.github/workflows/harness.yml) has run every check on it; on the merge,
[`land-session.yml`](.github/workflows/land-session.yml) reruns every check on the merged tree and tags the session. Not covered: the prose of the Paper and the Report, and the fidelity of the Appendix G
JavaScript checks to the Compassionism Simulation's source. The repository keeps every file in one flat
directory because each check copies its inputs by name.

## What is here

- **Data.** `neec_scores_v2.csv` (totals, domain scores, failures, tiers); `neec_corpus_v2.json` (score vectors);
  `criteria.json` (the 29 criteria with their clauses and anchors). `neec_scores.csv` and `neec_corpus.json` hold
  the version 1 scores on 26 criteria.
- **Generators.** `apply_owner_s84.py` (the scores), `build_evidence.py`, `build_report_v2.py`, `build_paper_v2.py`
  and `build_site.py`.
- **Scoring documents.** Ten systems have full scoring documents, `NEEC_<System>_scoring_scratch.md`; the
  thirteen earlier systems are scored in Paper v1.4 and carried onto the 26-criterion structure by
  `NEEC_Step1c_Retrofit_C1_2ab_C1_5.md`.
- **Protocol and contributing.** `SCORING_PROTOCOL.md`; [`NEEC_CONTRIBUTING.md`](NEEC_CONTRIBUTING.md).
- **Replication.** The issued blind kit (`replication_kit_OS_*`), the replicator's entry
  (`NEEC_OstromCommons_replication_scoring.md`), the record, and `compare_replication.py`.
- **Verification.** `run_all_checks.py` and the scripts it runs, each with its captured output
  (`*_output.txt`).
- **Pinned historical states.** `*_sNN_snapshot.*` files are byte-identical copies of files as they stood
  at session NN, so that each historical script runs against the corpus it was written for.
- **Working log.** `NEEC_Project_Handoff_NN.md`, one per working session.

## Contributing, citing, licence

Challenges to any score are welcome: open an issue naming the system, the criterion, the score you propose
and your evidence ([`NEEC_CONTRIBUTING.md`](NEEC_CONTRIBUTING.md) describes replication audits and the
scoring of new systems). To cite NEEC, use [`CITATION.cff`](CITATION.cff) ("Cite this repository" on
GitHub). Licensed under [CC BY 4.0](LICENSE).

Part of the [Better To Best Research Hub](https://bettertobest.github.io/research-hub/).
