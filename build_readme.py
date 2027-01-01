#!/usr/bin/env python3
"""
build_readme.py -- Session 34 (moved to the v2.0 scores in Session 88)
=================================================================================
Writes README.md, the repository's landing page, from the canonical data. The
score table, the tier counts, the corpus size, the example of a higher total in
a lower tier, and the number of reproducibility checks are computed here from
neec_scores_v2.csv and run_all_checks.py, never typed in, and run_all_checks.py
regenerates README.md and compares it byte for byte with the committed copy
(the protocol's version and review status are read from SCORING_PROTOCOL.md's header),
so the landing page cannot drift from the data. The prose is fixed text below;
edit it here, then rerun this script.

Run: python3 build_readme.py   (writes README.md beside itself; prints the file name)
"""
import csv
import importlib.util
import os
import json
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TIERS = ("Potentially Adequate", "Partially Adequate", "Structurally Inadequate")


def tier(fails):
    return TIERS[0] if fails < 3 else (TIERS[1] if fails <= 5 else TIERS[2])


with open(os.path.join(HERE, "neec_scores_v2.csv"), newline="", encoding="utf-8") as f:
    ROWS = list(csv.DictReader(f))
for r in ROWS:
    r["total"] = float(r["total_score"])
    r["fails"] = int(r["failures"])
    assert r["criteria_count"] == "29", r["system"]
    assert r["adequacy_tier"] == tier(r["fails"]), r["system"]
    assert r["total_percent"] == f"{int(r['total'] / 29 * 100 + 0.5)}%", r["system"]

spec = importlib.util.spec_from_file_location("harness", os.path.join(HERE, "run_all_checks.py"))
harness = importlib.util.module_from_spec(spec)
spec.loader.exec_module(harness)
N_CHECKS = len(harness.CHECKS)

import re  # noqa: E402  (the protocol's version and review status, read from its header)
with open(os.path.join(HERE, "SCORING_PROTOCOL.md"), encoding="utf-8") as f:
    HEAD = f.read(2000)
PROTOCOL_VERSION = re.search(r"\*\*Version (\S+) ", HEAD).group(1)
PROTOCOL_STATUS = (", owner review pending" if "review of the whole text is pending" in HEAD.replace("\n", " ")
                   else "")

with open(os.path.join(HERE, "criteria.json"), encoding="utf-8") as f:
    CRIT = json.load(f)
NC = CRIT["structure"]["criteria"]
N = len(ROWS)
COUNTS = {t: sum(r["adequacy_tier"] == t for r in ROWS) for t in TIERS}
ranked = sorted(ROWS, key=lambda r: -r["total"])  # stable: ties keep the CSV's order
for r in ranked:
    r["rank"] = 1 + sum(o["total"] > r["total"] for o in ROWS)
    r["tied"] = sum(o["total"] == r["total"] for o in ROWS) > 1

# The example of a higher total in a lower tier: the largest tier gap, then the largest score gap.
pairs = [(TIERS.index(a["adequacy_tier"]) - TIERS.index(b["adequacy_tier"]), a["total"] - b["total"], a, b)
         for a in ROWS for b in ROWS if a["total"] > b["total"]
         and TIERS.index(a["adequacy_tier"]) > TIERS.index(b["adequacy_tier"])]
gap, _, HI, LO = max(pairs, key=lambda p: (p[0], p[1]))
TOP = ranked[0]
assert TOP["system"] == "CCO-PTF-PTH-SZH-CIP" and ranked[1]["total"] < TOP["total"]


def fmt(x):
    return f"{x:.1f}"


def short(name):
    return name.split(" (")[0]


WORDS = {1: "one", 2: "two"}


table = ["| Rank | System | Score (of 29) | Percent | Structural failures | Adequacy tier |",
         "|---:|---|---:|---:|---:|---|"]
for r in ranked:
    table.append(f"| {r['rank']}{'=' if r['tied'] else ''} | {r['system']} | {fmt(r['total'])} | "
                 f"{r['total_percent']} | {r['fails']} | {r['adequacy_tier']} |")

V1 = "https://sites.google.com/view/normativeeconomicevaluation"
HUB = "https://bettertobest.github.io/research-hub/"
TEXT = f"""# NEEC: Normative Economic Evaluation Criteria

NEEC compares economic systems on one fixed set of normative criteria, so that systems as different as
Nordic social democracy, Georgism and state capitalism can be set side by side, with every score traceable
to stated evidence. Version 2 scores **{N} systems** on **{NC} criteria** in five domains: Material Security,
Human Autonomy, System Resilience, Ethical Integrity and Implementation Viability.

> **Status: version 2.0, scores frozen, texts in draft.** The scores are frozen at the `s84` tag.
> [Paper v2.0](NEEC_Paper_v2_0.md) and Report v2.0 ([front matter](NEEC_Report_v2_0_Front_Matter.md),
> [Part I](NEEC_Report_v2_0_Part_I.md), [Part II](NEEC_Report_v2_0_Part_II.md)) are drafts awaiting the owner's
> review. Nothing here has been reviewed by an independent economist. Version 1 (12 systems, 25 criteria) is on the
> [original site]({V1}/home), with its [Paper]({V1}/paper) and [Report]({V1}/report).

## How a system is scored

Each criterion is scored 0, 0.5 or 1, and a 0 on any criterion counts as a **structural failure**. The
adequacy tier depends only on the number of structural failures, not on the total: 0 to 2 failures,
Potentially Adequate; 3 to 5, Partially Adequate; 6 or more, Structurally Inadequate. A higher total can
therefore sit in a lower tier: {short(HI['system'])} ({fmt(HI['total'])}/29, {HI['fails']} failures) outscores
{short(LO['system'])} ({fmt(LO['total'])}/29, {LO['fails']} failure{'' if LO['fails'] == 1 else 's'}) and sits {WORDS[gap]} tier{'s' if gap > 1 else ''} lower.

[`SCORING_PROTOCOL.md`](SCORING_PROTOCOL.md) (version {PROTOCOL_VERSION}{PROTOCOL_STATUS}) states how each
criterion is scored and what a scoring document must contain. Close calls are recorded rather than
smoothed over: each scoring document registers the scores a reasonable scorer could set differently, in
which direction, and what they would do to the total and the tier.

## Current scores (equal weighting)

{N} systems: {COUNTS[TIERS[0]]} Potentially Adequate, {COUNTS[TIERS[1]]} Partially Adequate,
{COUNTS[TIERS[2]]} Structurally Inadequate. Rank is the competition rank; `=` marks a tie.

""" + "\n".join(table) + f"""

**First place rests on decisions by one of the authors.** On the readings alone, without those decisions,
{TOP['system']} stands level for fifth, and Nordic Social Democracy, Market Socialism and Participatory
Economics share first place. [Paper v2.0](NEEC_Paper_v2_0.md), section 8, gives both standings.

Source: [`neec_scores_v2.csv`](neec_scores_v2.csv); the score vectors are in
[`neec_corpus_v2.json`](neec_corpus_v2.json), and every reading and source is in [`evidence/`](evidence). Tiers do not
depend on weights; [`weighting_s83.py`](weighting_s83.py) tests the ranking under four weighting schemes. A 1.0 needs
every clause of a criterion's threshold shown by an estimate. Scores change only through a recorded pass applied by
script. The version 1 scores on 26 criteria are kept in [`neec_scores.csv`](neec_scores.csv).

## Disclosure

NEEC is written by Duke Johnson and Claude (Anthropic). Duke Johnson designed {TOP['system']}, one of the
scored systems, and it ranks first ({fmt(TOP['total'])}/29) on the scores as decided; Claude does the scoring and the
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

This runs {N_CHECKS} checks. Each copies exactly the files one script needs into a fresh temporary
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
  `criteria.json` (the {NC} criteria with their clauses and anchors). `neec_scores.csv` and `neec_corpus.json` hold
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

Part of the [Better To Best Research Hub]({HUB}).
"""

with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
print("README.md")
