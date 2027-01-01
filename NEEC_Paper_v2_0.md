# NEEC: Normative Economic Evaluation Criteria

**Paper v2.0.** Duke Johnson (independent researcher) and Claude (Anthropic). January 2027. CC BY 4.0.

> **Draft, not yet reviewed by the owner or by an independent economist.** The scores are those of the `s84` release tag. Tables between `generated` markers are written by `build_paper_v2.py` from the project's data files and checked with them; the text around them is written by hand. This paper replaces [Paper v1.4](NEEC_Paper_v1_4.md) as the statement of the method and the results. Version 1.4 stays available as the record of how the framework developed.

## Abstract

Economic systems are usually compared one indicator at a time, and the values behind the choice of indicator often go unstated. NEEC (Normative Economic Evaluation Criteria) states its values openly and tests whole systems against one fixed set of 29 criteria in five domains: material security, human autonomy, system resilience, ethical integrity and implementation viability. Each criterion has a numerical or checkable threshold. We applied it to 23 entries: national economies as configured, single mechanisms such as a basic income or a land value tax, and complete designs that have never been built. A score of 1 needs every clause of the threshold to be shown by an estimate; a description of what a system would achieve is not enough.

Under that rule only 39 of 667 cells score 1.0, and no entry passes more than four of the 29 criteria. The main finding is about evidence: most of the quantities that would show an economic system works have not been measured, for existing economies or for designs. Totals run from 16.5 to 6.5 of 29. The highest total belongs to a design by one of the two authors, CCO-PTF-PTH-SZH-CIP, and that place depends on scoring decisions the same author made. Without those decisions it is level for fifth, and Nordic Social Democracy, Market Socialism and Participatory Economics share first place. We report both standings. The scores were read by an AI model and have not been reviewed by an independent economist.

## Conflict of interest, stated first

Duke Johnson designed one of the scored entries, CCO-PTF-PTH-SZH-CIP (called CCO-PTF-CIP-SZH in records before October 2026), and is an author of NEEC. Three facts follow from this, and the results cannot be read fairly without them.

1. **The entry's first place rests on the author's own decisions.** Four of its cells were raised from 0.5 to 1.0 by decisions of Duke Johnson, each against the reading the scoring process had reached. They are worth 2.0 of its 16.5 points. Section 8 lists them with the reading each replaced.
2. **An outside reader did not support them as a group.** An outside AI model read every cell without seeing any score. It agreed with the raised score on one of the four cells and read the other three at 0.5.
3. **Two decisions went the other way.** When the outside review was adjudicated, two more of the entry's 1.0s were found to lack support, and Duke Johnson accepted both reductions.

Claude, the other author, is an AI model made by Anthropic. Claude made the readings, built the tools and wrote this text, and also engineered the simulation that supplies much of the evidence on this entry. That is a second reason for outside checking.

## 1. Introduction

### 1.1 The question

Which economic systems can support human flourishing under the conditions people are likely to face? Growth, employment and inflation each answer part of that question. None says whether people are free to refuse bad work, whether the system survives a combined shock, or whether its costs fall on people who are not yet born. Choosing one indicator over another is already a judgment about what matters.

NEEC makes that judgment explicit. It names the conditions an economy ought to meet, sets a threshold for each, and asks of every system: what shows that this threshold is met?

### 1.2 What is new in version 2.0

Version 1 scored systems against 25, later 26, criteria and often gave full marks on a design's own description of its effects. Version 2.0 makes four changes:

- **A stricter rule for evidence.** Every clause of a threshold is read separately. A clause with no estimate behind it is "not shown" and cannot support a 1.0.
- **Three new criteria:** civil liberties and the rule of law (C2.6), productive and innovative capacity (C3.6), and harm internalization (C4.6).
- **Sharper thresholds.** Most thresholds now name their indicator, and some restate their bar.
- **Two further readings.** Claude re-read 221 cells blind to the earlier score, and an outside model read all 667.

The effect was large. Version 1 gave 184 of its 598 cells a 1.0. Version 2.0 gives 39 of 667. CCO-PTF-PTH-SZH-CIP fell from 24.5 of 26 (94%) to 16.5 of 29 (57%), the largest fall of any entry.

### 1.3 Related work

NEEC belongs with attempts to judge economies by more than output. Sen (1999) argues for judging development by what people are able to do and be. O'Neill and colleagues (2018) and Fanning and colleagues (2022) compare nations' social outcomes with their use of planetary boundaries; their data are used directly in C4.2. The OECD and the European Commission's Joint Research Centre (2008) set out good practice for composite indicators, including testing how far a ranking depends on weights, which section 7 does. NEEC differs in scoring designs and single mechanisms beside existing economies. That widens the question and also creates its hardest problem, since a design has no record (section 9).

## 2. Scope and position

NEEC evaluates national economies, mechanisms that could operate within one, and designs for a whole economy. It is not a forecast, not a welfare function, and not a full account of a good life.

It is normative. Someone who rejects a premise or a criterion can reject the scores that rest on it, and the structure is meant to make that easy: each applied criterion names the core criteria it comes from, and [the site](https://bettertobest.github.io/NormativeEvaluation/) lets a reader change the weights.

NEEC would be undermined by showing that its criteria contradict one another, that a premise is false, that a threshold is badly chosen, or that a reading does not follow from its source. The last is the easiest to test and the most useful.

## 3. Six premises

The criteria start from six premises about present economies. They are premises, not findings of this paper. Some are contested. On the first, Frey and Osborne (2017) estimated that many jobs could be automated, while Acemoglu and Restrepo (2019) show that automation also creates tasks in which labour has the advantage; NEEC asks only whether a system would cope if paid work shrank. On the fifth and sixth, Gilens and Page (2014) find that economic elites and organized business have substantial independent influence on US policy while average citizens have little, and Solt (2008) finds that inequality lowers political engagement among all but the richest. Version 1.4 attached further statistics to the premises. They have not been rechecked for this version and are not repeated here.

<!-- generated:premises -->
### Premise 1: Automation and Labor Decoupling

**Statement:** AI and automation reduce the long-run necessity of human labor for material production.

### Premise 2: Economic Coercion as Distinct Harm

**Statement:** Coercion arising from deprivation produces measurable social harm independent of efficiency considerations.

### Premise 3: Crises Are Structural, Not Anomalous

**Statement:** Recurrent shocks are features of complex systems, not deviations from normal conditions.

### Premise 4: Ecological Hard Constraints

**Statement:** Biophysical limits are non-negotiable boundaries that economic activity must respect.

### Premise 5: Governance Capture Without Safeguards

**Statement:** All governance systems are vulnerable to elite capture without explicit institutional design to resist it.

### Premise 6: Economic Systems Shape Political Legitimacy

**Statement:** Distribution of economic power affects state capacity and democratic function. System design cannot be separated from governance design.
<!-- /generated -->

## 4. Fourteen core criteria

From the premises, NEEC Core states 14 principles. They are the philosophical layer; the 29 applied criteria in section 5 make them testable.

<!-- generated:core -->
### N1. Human Flourishing Primacy

**Principle:** The system’s primary objective is the material, psychological, and social well-being of humans, not derivative proxies.

### N2. Labor Non-Necessity

**Principle:** Survival and dignity are not contingent on participation in labor markets.

### N3. Coercion Minimization

**Principle:** The system minimizes economic compulsion, particularly coercion arising from deprivation.

### N4. Universal Wealth Access

**Principle:** All participants have access to wealth-building mechanisms, not merely income transfers.

### N5. Crisis and Shock Robustness

**Principle:** The system remains functional under recessions, technological shocks, pandemics, financial crises, and compound disasters.

### N6. Ecological Compliance

**Principle:** Economic activity remains within ecological carrying capacities.

### N7. Governance Legitimacy and Anti-Capture

**Principle:** Decision-making structures resist elite capture and maintain democratic legitimacy.

### N8. Epistemic Adaptability

**Principle:** The system can update rules and parameters based on new information without collapse.

### N9. Partial and Parallel Deployability

**Principle:** The system can be introduced incrementally alongside existing institutions.

### N10. Failure-Mode Transparency

**Principle:** Failure states are legible, diagnosable, and correctable rather than hidden or externalized.

### N11. Automation Compatibility

**Principle:** The system remains stable as productivity becomes decoupled from human labor input.

### N12. Intergenerational Equity

**Principle:** Benefits and costs are not systematically shifted onto future generations.

### N13. Incentive Alignment (Micro ↔ Macro)

**Principle:** Individual incentives align with collective outcomes. Optimization at individual level produces desirable aggregate results.

### N14. Global Scalability Without Extraction

**Principle:** The system scales across populations and geographies without relying on externalized exploitation or unequal exchange.
<!-- /generated -->

## 5. The 29 applied criteria

The table gives each criterion's pass threshold as scored. Definitions, anchors, the reasons for each threshold and the alternatives considered are on the site's Criteria and Thresholds pages and in `criteria.json`.

<!-- generated:criteria -->
| Criterion | Pass threshold | Change from v1 | 1.0 | 0.5 | 0.0 |
|---|---|---|---:|---:|---:|
| C1.1 Poverty Elimination Capacity | ≥90% poverty reduction within 20 years under base scenario, ≥85% under stress testing | indicator named | 0 | 21 | 2 |
| C1.2a Wealth Building for Resilience | ≥$60,000 median net-wealth accumulation over 20 years for 70%+ of participants, in constant 2019 US dollars at purchasing-power parity | restated | 1 | 12 | 10 |
| C1.2b Prevention of Exploitative Accumulation | Gini <0.35 for wealth distribution | reworded | 0 | 15 | 8 |
| C1.3 Housing Security | ≥88% housing stability over 5-year periods, housing costs ≤30% of disposable income at 80% of regional median household disposable income | restated | 1 | 19 | 3 |
| C1.4 Automation Resilience | Poverty <8% and aggregate demand >85% baseline in each of the 30%, 50% and 70% displacement scenarios | indicator named | 0 | 18 | 5 |
| C1.5 Universal Wealth Access | ≥80% population with an active wealth-accumulation pathway | reworded | 1 | 12 | 10 |
| C2.1 Freedom from Coercion | ≥70% report genuine autonomy in major life decisions, validated through revealed preference showing acceptance of initially refused employment/living situations when alternatives exist | indicator named | 0 | 18 | 5 |
| C2.2 Labor Non-Necessity | Unconditional provision covering 100% of basic needs (housing, food, healthcare, utilities) for all residents | reworded | 1 | 11 | 11 |
| C2.3 Creative Development Opportunities | ≥50% regular creative engagement, average 10+ hours weekly on non-subsistence pursuits, meaning/purpose satisfaction scores ≥70/100 | indicator named | 0 | 22 | 1 |
| C2.4 Democratic Participation | ≥70% participation in democratic processes, ≥35% citizen proposals adopted, ≥65% satisfaction with responsiveness | indicator named | 0 | 19 | 4 |
| C2.5 Exit Rights and Mobility | Exit feasible within 3 months without material penalty, no differential treatment, geographic mobility maintained | clauses deleted | 3 | 19 | 1 |
| C2.6 Civil Liberties and Rule of Law | Civil-liberties score ≥53 of 60 on the Freedom House checklist; informed consent to medical treatment protected in law; any compulsory treatment, vaccination, quarantine or isolation prescribed by law, time-limited and open to independent judicial review | new | 0 | 21 | 2 |
| C3.1 Crisis Response Capacity | Response within 72 hours, scaling 1:1 with crisis severity (30% GDP decline = 30% benefit increase), ≥90% population coverage | indicator named | 0 | 20 | 3 |
| C3.2 Inflation Control Mechanisms | Long-term inflation ≤3%, stress test inflation ≤5% (when external 8%), automatic adjustment preventing runaway inflation | unchanged | 2 | 21 | 0 |
| C3.3 Multi-Failure Resistance | Maintain core functions across ≥3 of 4 compound scenarios with degradation <20% | reworded | 0 | 21 | 2 |
| C3.4 Epistemic Adaptability | ≥30% parameter adjustability range, policy updates within 6 months of evidence, changes open to challenge and reversal by those affected, zero collapses during parameter adjustments | restated | 5 | 16 | 2 |
| C3.5 Failure-Mode Transparency | Failure detection within 1 week, diagnosis success ≥80%, correction success ≥70%, externalization <10% of total costs | indicator named | 0 | 18 | 5 |
| C3.6 Productive and Innovative Capacity | Real output per hour worked non-declining over 20 years, total factor productivity non-declining over 20 years, basic-needs output sustained at the system's own working time | new | 3 | 20 | 0 |
| C4.1 Intergenerational Justice | Debt-to-GDP <80%, positive wealth transfer to next generation | restated | 1 | 22 | 0 |
| C4.2 Ecological Compliance | Consumption-based carbon emissions falling ≥3.8% a year, biodiversity neutral or positive, resource extraction ≤ regeneration, no more than two of the four nationally downscaled planetary boundaries transgressed | restated | 0 | 17 | 6 |
| C4.3 Group Equity | Disparity reduction ≥5 percentage points every 5 years, convergence trajectory toward <20% disparities within 30 years, on each declared axis, non-citizen residents included | restated | 0 | 19 | 4 |
| C4.4 Power Distribution | Democratic accountability for ≥80% of major decisions, removal/replacement mechanisms functional | restated | 3 | 15 | 5 |
| C4.5 Exploitation Elimination | Extraction rates <10% GDP, genuine exit rights from exploitative relationships | clauses deleted | 3 | 13 | 7 |
| C4.6 Harm Internalization | Mortality attributed to pollution non-increasing over 20 years; those who cause harm to health or the environment liable for it, enforceably by those harmed; regulation of food, water, air, chemicals and medicines applied and enforced without improper influence (for a configured national economy, a World Justice Project sub-factor 6.2 score of 0.77 or more) | new | 0 | 22 | 1 |
| C5.1 Proven Component Foundation | ≥70% of system components proven through ≥20 years operation at scale ≥10,000 participants, with documented outcomes matching claimed benefits | reworded | 2 | 21 | 0 |
| C5.2 Staged Transition Pathways | Staged (≥4 phases) and rapid (≤36 months) deployment, with specific milestones, resource requirements and risk mitigation, each shown feasible by precedent or component evidence | restated | 2 | 19 | 2 |
| C5.3 Partial and Parallel Deployability | Viable at ≥30% participation, coexistence with traditional markets maintaining ≥90% economic activity, scaling pathway validated through modeling, coordination protocols established | unchanged | 7 | 14 | 2 |
| C5.4 Political Coalition Potential | ≥60% support across political spectrum, ≥65% opposition to repeal, survival probability ≥80% across administration changes | unchanged | 1 | 19 | 3 |
| C5.5 Cultural Adaptability | Viable across ≥3 economic contexts (high/middle/low income), ≥5 cultural contexts, parameter flexibility ≥40% adjustment range, successful operation validated across diverse implementations | unchanged | 3 | 18 | 2 |
<!-- /generated -->

Thresholds are judgments. Each has a stated reason, and the alternatives that were weighed are published, but a different and defensible bar would change some scores.

## 6. Method

### 6.1 The scale

- **1.0, pass.** Every clause of the threshold is shown to be met, each on its own estimate.
- **0.5, partial.** A real mechanism exists, but at least one clause falls short, is not shown, or is beyond what the mechanism could govern.
- **0.0, structural failure.** Nothing in the system addresses the criterion, or the system rejects the concern, or the best evidence is far below the threshold with no credible route to it.

Silence counts neither way: a missing estimate blocks a 1.0 and does not by itself cause a 0.0.

### 6.2 Three kinds of entry

- **Configured national economies** (6) are read on statistics and law for everyone who lives there, including migrant workers.
- **Mechanisms** (8) are read as if used everywhere they could be. Results that belong to the host country are not credited to them.
- **Comprehensive designs** (9) are read on their authors' documents and any published model.

### 6.3 Totals and tiers

All criteria count equally, for a maximum of 29. The tier depends only on the number of 0.0s: none to two is Potentially Adequate, three to five Partially Adequate, six or more Structurally Inadequate. The idea is that a strong score in one area should not hide failures in others. These bands were set for 26 criteria and kept for 29. Scaling them in proportion would put the cut-offs at 2.2 and 5.6 failures, which in whole numbers gives every entry the same tier.

"Potentially Adequate" means few failures against these criteria. It does not mean a system has been shown to work.

### 6.4 How the readings were made

1. **The first pass.** Claude read cells on the version 2.0 criteria, clause by clause. Across all five steps 519 of the 667 were read this way. The other 148, on criteria whose threshold was unchanged or only reworded, kept their version 1 score.
2. **A blind re-read.** Claude read 221 of the cells again without seeing the earlier verdict; 28 verdicts changed.
3. **The author's decisions.** Changes to CCO-PTF-PTH-SZH-CIP were reserved to Duke Johnson (section 8).
4. **An outside blind reader.** A model from another maker, NVIDIA's Nemotron 3 Ultra, read all 667 cells under rules registered before the run. It saw the criteria and source packs, and no score.
5. **Adjudication.** Claude settled every disagreement on the sources under one written rule.

The outside reader agreed with NEEC's verdict on 490 of 667 cells (73.5%) and on 56.1% of individual clauses. Of the 177 disagreements, 150 held NEEC's verdict, 18 changed it, four went to Duke Johnson, and five were cells already settled by Duke Johnson's decisions, which stood. Much of the outside reading drew on the model's own knowledge more than on the pack.

This is a check on consistency, not independent validation. Claude made the scores and also judged the disagreements.

## 7. Results

### 7.1 The standing

<!-- generated:standing -->
| Rank | Entry | Total of 29 | D1 | D2 | D3 | D4 | D5 | Failures | Tier |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | CCO-PTF-PTH-SZH-CIP | 16.5 | 3.5 | 3.5 | 4.0 | 3.0 | 2.5 | 0 | Potentially Adequate |
| 2 | Nordic Social Democracy | 15.5 | 3.5 | 3.0 | 3.0 | 3.0 | 3.0 | 0 | Potentially Adequate |
| 2 | Market Socialism | 15.5 | 3.0 | 3.0 | 3.5 | 3.5 | 2.5 | 0 | Potentially Adequate |
| 2 | Participatory Economics | 15.5 | 3.0 | 3.0 | 3.0 | 4.0 | 2.5 | 0 | Potentially Adequate |
| 5 | Integral | 15.0 | 2.0 | 3.0 | 3.5 | 4.0 | 2.5 | 2 | Potentially Adequate |
| 5 | Sovereign Wealth Fund Statism | 15.0 | 2.5 | 3.0 | 3.5 | 2.5 | 3.5 | 2 | Potentially Adequate |
| 5 | Ostrom-Style Commons Governance | 15.0 | 2.0 | 2.5 | 3.5 | 3.0 | 4.0 | 3 | Partially Adequate |
| 8 | Universal Basic Income | 14.0 | 1.5 | 3.5 | 2.5 | 3.0 | 3.5 | 4 | Partially Adequate |
| 8 | Degrowth Economics | 14.0 | 3.0 | 3.0 | 3.0 | 3.0 | 2.0 | 1 | Potentially Adequate |
| 8 | Georgism / Land Value Tax | 14.0 | 2.0 | 3.0 | 3.0 | 3.0 | 3.0 | 2 | Potentially Adequate |
| 8 | Islamic Finance / Profit-Sharing Banking | 14.0 | 2.0 | 2.5 | 3.0 | 3.0 | 3.5 | 3 | Partially Adequate |
| 12 | Mutual Credit / LETS | 13.5 | 1.5 | 3.0 | 3.0 | 3.0 | 3.0 | 3 | Partially Adequate |
| 12 | State Capitalism / Singapore | 13.5 | 3.0 | 2.5 | 3.5 | 2.0 | 2.5 | 3 | Partially Adequate |
| 14 | Status Quo Market Capitalism | 13.0 | 2.0 | 2.5 | 3.5 | 1.5 | 3.5 | 6 | Structurally Inadequate |
| 14 | Universal Basic Services | 13.0 | 1.5 | 3.0 | 2.5 | 3.0 | 3.0 | 4 | Partially Adequate |
| 16 | MMT + Job Guarantee | 12.5 | 2.0 | 2.5 | 2.5 | 3.0 | 2.5 | 4 | Partially Adequate |
| 17 | Fully Automated Luxury Communism | 12.0 | 2.0 | 3.0 | 2.5 | 3.5 | 1.0 | 7 | Structurally Inadequate |
| 18 | Stakeholder Capitalism | 11.5 | 2.0 | 2.5 | 3.0 | 2.0 | 2.0 | 6 | Structurally Inadequate |
| 18 | State Capitalism / China | 11.5 | 3.0 | 1.0 | 3.5 | 1.5 | 2.5 | 8 | Structurally Inadequate |
| 20 | State Capitalism / Qatar | 10.0 | 2.5 | 1.5 | 2.5 | 1.5 | 2.0 | 10 | Structurally Inadequate |
| 21 | Libertarian Minarchism | 9.5 | 1.0 | 2.5 | 2.0 | 1.5 | 2.5 | 11 | Structurally Inadequate |
| 21 | Doughnut Economics | 9.5 | 0.5 | 2.0 | 2.5 | 2.0 | 2.5 | 10 | Structurally Inadequate |
| 23 | Centrally Planned Socialism | 6.5 | 2.5 | 0.0 | 1.5 | 1.5 | 1.0 | 17 | Structurally Inadequate |
<!-- /generated -->

D1 to D5 are the domain sums. Ties share a rank. The [Report](NEEC_Report_v2_0_Part_I.md) gives the clause-by-clause reading behind every cell, and the evidence files give every source.

### 7.2 What the scores show

**Most of what would show success is not measured.** Of 667 cells, 39 score 1.0, 522 score 0.5 and 106 score 0.0. On 13 of the 29 criteria no entry passes, including poverty elimination (C1.1), automation resilience (C1.4), crisis response (C3.1) and ecological compliance (C4.2). That does not show that every system fails at these things. It shows that no source demonstrates success at the level asked.

**The failures tell systems apart better than the totals do.** The top 11 entries lie within 2.5 points. Failures run from none (four entries) to 17 (Centrally Planned Socialism). Concentrated failures are the firmest pattern in the data, and the order of entries near the top is the weakest.

**Designs and records fail differently.** Domain 5, which asks for proof in practice, has 15 passes, the most of any domain, and none belongs to a comprehensive design. In Domain 4 the passes on power and exploitation (C4.4 and C4.5) all belong to designs, because there the structure of the system decides the question. On productive capacity (C3.6) the three passes are measured economies. The designs are unmeasured there, which is different from being less productive.

**No system dominates.** One entry dominates another when it scores at least as high on every criterion and higher on one. Only 24 of the 506 ordered pairs qualify, and 17 of the 23 entries are dominated by nobody. For most pairs, which system is better depends on which criteria a reader cares about.

### 7.3 How firm the order is

We recalculated the totals under four weightings and with each criterion removed in turn, for the scores as decided and for the readings alone.

<!-- generated:robustness -->
| Test | First on the scores as decided | First on the readings alone |
|---|---|---|
| All criteria equal | CCO-PTF-PTH-SZH-CIP, by 1.00 | Nordic Social Democracy, Market Socialism and Participatory Economics, by 0.50 |
| Material security (Domain 1) doubled | CCO-PTF-PTH-SZH-CIP, by 1.00 | Nordic Social Democracy, by 0.50 |
| Implementation viability (Domain 5) halved | CCO-PTF-PTH-SZH-CIP, by 1.00 | Market Socialism and Participatory Economics, by 0.25 |
| Automation and ecology (C1.4, C4.2) tripled | CCO-PTF-PTH-SZH-CIP, by 1.00 | Nordic Social Democracy, Market Socialism and Participatory Economics, by 0.50 |
| Each criterion removed in turn | the same entry first in 29 of 29 | the same 3 entries first in 23 of 29 |
<!-- /generated -->

On the scores as decided, first place is stable to weights. That says little about whether the underlying scores are right, because every scheme uses the same cells. When each close call registered for the leader goes down and each one for Nordic Social Democracy goes up, the order reverses, 17.5 to 14.5.

## 8. The design by one of the authors

### 8.1 The standing with and without the author's decisions

<!-- generated:withwithout -->
| Entry | As decided | Without C3.2's raise | Without C1.2a's | Without C2.5's | Without C3.4's | Without C3.4's for Integral and Ostrom | Without C3.4's reductions | Without C2.2's and C5.3's reductions | Readings alone |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CCO-PTF-PTH-SZH-CIP | 16.5 (1) | 16.0 (1) | 16.0 (1) | 16.0 (1) | 16.0 (1) | 16.5 (1) | 16.5 (1) | 17.5 (1) | 14.5 (5) |
| Nordic Social Democracy | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (3) | 15.5 (2) | 15.5 (1) |
| Market Socialism | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (3) | 15.5 (2) | 15.5 (1) |
| Participatory Economics | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 15.5 (2) | 16.0 (2) | 15.5 (2) | 15.5 (1) |
| Integral | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 14.5 (6) | 15.0 (5) | 15.0 (5) | 14.5 (5) |
| Sovereign Wealth Fund Statism | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (4) |
| Ostrom-Style Commons Governance | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 15.0 (5) | 14.5 (6) | 15.0 (5) | 15.0 (5) | 14.5 (5) |
| Universal Basic Income | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (9) | 14.0 (8) | 14.0 (8) |
| Degrowth Economics | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.5 (8) | 14.0 (8) | 14.0 (8) |
| Georgism / Land Value Tax | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (8) | 14.0 (9) | 14.0 (8) | 14.0 (8) |
<!-- /generated -->

The last column restores every cell to its reading. CCO-PTF-PTH-SZH-CIP then totals 14.5 and stands fifth, level with Integral and Ostrom-Style Commons Governance.

### 8.2 The four raises

| Criterion | The reading (0.5) | The decision (1.0) | Outside reader |
|---|---|---|---:|
| C1.2a, wealth building | The bar is met only if new output backs every dollar the programme pays. The design's documents do not show that, and without it 13.9% of participants reach the bar, not 70%. | The backing is an original feature of the design and is read as holding. With it, 91.1% reach the bar in the model. | 0.5 |
| C2.5, exit rights | Someone who leaves public trust housing early gives up most of the equity built there, a material penalty. | A person who never joined would not hold that equity, so a leaver is no worse off than a non-member. | 0.5 |
| C3.2, inflation control | The price result depends on the same backing. | The same reading of the backing as in C1.2a. | 1.0 |
| C3.4, adaptability | In the test, cutting the allowance raised hardship by 10 points or more in many runs. | A collapse means runaway prices or a failed run, and not the direct effect of a smaller allowance. | 0.5 |

For C3.4 the test was fixed before the run and reinterpreted afterwards. A fifth decision cleared one clause of C3.4 for other entries with the same pattern; it still raises Integral and Ostrom-Style Commons Governance, and two entries it had raised were later returned to 0.5.

### 8.3 What the evidence on this design says now

**The backing assumption carries the favourable results.** Two of the four raises depend on it. The simulation has moved on since the version scored here (v5.6.0). Its v5.9 release states that results hold only if every dollar paid is matched by new output, that this is the design's statement and not something the model shows, and that the model's own mechanism reaches about 1% of it, with prices then rising 15 to 53 points a year. By the rule Duke Johnson set, a simulation version does not reopen these two scores; an empirical study would. A reader who does not grant the assumption should use the last column of the table above.

**One clause has lost its source.** C3.2 asks that inflation stay at or below 5% when outside inflation is 8%. The only evidence was a figure of 3.2% in one of the design's own papers. The Research Hub withdrew that figure in November 2026 because it came from no run or source. Two simulation studies published in December 2026 and January 2027 ran the design at 8% outside inflation. In all 60 of their design settings prices rose 8.1% to 8.5% a year over the first 20 years, against 8.0% without the design, even with the prices of food, utilities and public transportation held fixed at Public Trust Foundations. Two limits apply: the model passes outside inflation through to prices in full by construction, and the held prices cover at most about 7% of what a person buys. A further study, which holds rent as well, is being prepared. On the evidence so far the clause is not shown under section 6.1, which points to 0.5 for the cell and 16.0 for the entry, still first alone, by 0.5. The scores are frozen, and the table keeps 16.5 until that study is in and Duke Johnson decides. Some supporting figures for other cells of this entry were withdrawn at the same time; the passes on C1.2a, C2.5 and C3.4 do not depend on them.

**The evidence is still being revised.** Several papers about the design are being corrected, and a study of what happens when the prices of essentials, including rent, are held steady is under way. This paper uses no figure from unfinished papers or studies. The simulation's results on housing costs and held prices should be treated as incomplete.

## 9. Objections and limits

**"The values are contestable."** Yes. They are written down so that they can be contested.

**"The thresholds are arbitrary."** They are judgments with published reasons. Several are so demanding that no system passes, which limits how well those criteria separate entries.

**"A score of 0.5 means too many things."** This is the strongest objection. More than three quarters of the cells are 0.5. It covers a system just short of a bar, one that was never measured, and a mechanism that could not govern the question. The total adds them together. The clause readings in the Report keep them apart, and we recommend reading those before the totals.

**"Designs and real economies cannot share a scale."** They are held to one rule but not to one kind of evidence. Real economies are scored on records that include their failures. Designs are scored on documents that describe intentions. The evidence rule and Domain 5 reduce the advantage this gives designs, but do not remove it. Comparisons within a kind of entry are safer than comparisons across kinds.

**"The authors favour their own design."** Section 8 gives a reader what is needed to discount it.

**"An AI did the scoring."** Yes. The sources, readings and scripts are public so that each step can be checked. Models can share the same errors, so agreement between two of them is weak evidence of correctness.

Further limits:

- **Held cells.** 148 cells keep their version 1 score, and the outside review was the only second reading they had.
- **Evidence out of reach.** Some statutes and survey tables could not be opened. The [Limits page](https://bettertobest.github.io/NormativeEvaluation/limits.html) lists them.
- **One outside reader, run once.** A rerun would not give identical answers.
- **No expert review.** No independent economist has reviewed the criteria, the thresholds or the scores.

## 10. Conclusion

NEEC asks every economic system to show, clause by clause, that it meets a stated set of conditions. Applied strictly, no system does. A group of quite different systems (a social democracy, a market socialism, a participatory economy, sovereign wealth funds, commons governance and two recent designs) has few failures and similar totals. The differences within that group are smaller than the uncertainty in the scores.

Three things would improve the result most: an independent economist's review of the thresholds and the contested cells; measurement of the quantities that no source reports, starting with autonomy, responsiveness and outcomes under combined shocks; and pilots that would let designs be scored on records.

Version 2.1 is planned to add two entries: the current form of the authors' framework, under the name OEIAS, and one further design. Both wait until the papers they would be scored on are settled.

## How to check or challenge a score

Every score can be challenged through [the site's Contribute page](https://bettertobest.github.io/NormativeEvaluation/contribute.html) or an issue in [the repository](https://github.com/BetterToBest/NormativeEvaluation). Name the entry, the criterion, the score you propose and the evidence. A change is made only by a recorded pass applied by script, and the earlier score stays in the record. To rerun every check, use `python3 run_all_checks.py`.

## Declarations

**Contributions.** Duke Johnson: the concept, the premises, the design of CCO-PTF-PTH-SZH-CIP, and the reserved decisions. Claude (Anthropic): the criteria's formal statement, the readings, the adjudication, the software and the text.

**Competing interests.** As stated at the start of the paper. Duke Johnson described the design first in *Better to Best* (2017).

**Funding.** No specific grant.

**Data and code.** All scores, readings, sources and scripts are at <https://github.com/BetterToBest/NormativeEvaluation>. Documents are licensed CC BY 4.0 and code Apache-2.0.

## References

Acemoglu, D., & Restrepo, P. (2019). Automation and new tasks: How technology displaces and reinstates labor. *Journal of Economic Perspectives*, 33(2), 3-30. https://doi.org/10.1257/jep.33.2.3

Fanning, A. L., O'Neill, D. W., Hickel, J., & Roux, N. (2022). The social shortfall and ecological overshoot of nations. *Nature Sustainability*, 5, 26-36. https://doi.org/10.1038/s41893-021-00799-z

Frey, C. B., & Osborne, M. A. (2017). The future of employment: How susceptible are jobs to computerisation? *Technological Forecasting and Social Change*, 114, 254-280. https://doi.org/10.1016/j.techfore.2016.08.019

Gilens, M., & Page, B. I. (2014). Testing theories of American politics: Elites, interest groups, and average citizens. *Perspectives on Politics*, 12(3), 564-581. https://doi.org/10.1017/S1537592714001595

Johnson, D. (2017). *Better to Best: Novel Ideas to Improve Governments, Economies, and Societies*. Self-published.

OECD & European Commission Joint Research Centre. (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing. https://doi.org/10.1787/9789264043466-en

O'Neill, D. W., Fanning, A. L., Lamb, W. F., & Steinberger, J. K. (2018). A good life for all within planetary boundaries. *Nature Sustainability*, 1, 88-95. https://doi.org/10.1038/s41893-018-0021-4

Sen, A. (1999). *Development as Freedom*. Oxford University Press.

Solt, F. (2008). Economic inequality and democratic political engagement. *American Journal of Political Science*, 52(1), 48-60. https://doi.org/10.1111/j.1540-5907.2007.00298.x
