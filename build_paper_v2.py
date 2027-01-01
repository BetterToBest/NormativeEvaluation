#!/usr/bin/env python3
"""
build_paper_v2.py -- the generated parts of NEEC Paper v2.0 (Session 88, ledger S42)
===================================================================================
Writes the parts of NEEC_Paper_v2_0.md between its '<!-- generated:NAME -->' and '<!-- /generated -->' markers; the prose
between them is written by hand and never touched here.

  premises, core   the six premises and 14 core criteria, in Paper v1.4's words (NEEC_Paper_v1_4.md, sections 3 and 4)
  criteria         the 29 criteria: pass threshold, revision class, and how many entries score 1.0, 0.5 and 0.0
  standing         totals, domain sums, failures, tiers
  robustness       first place under the four weighting schemes and when each criterion is dropped
  withwithout      NEEC_OwnerItems_s84.md's table of the standing with and without each owner decision, with plain headings

Scores come from neec_corpus_v2.json, schemes and states from weighting_s83.py. It changes no score. The counts the prose
quotes (39, 522 and 106 cells; 13 criteria with no pass; 24 dominance pairs, 17 entries undominated) are asserted here.

Usage: python3 build_paper_v2.py           write the generated parts
       python3 build_paper_v2.py --check   compare with the file (exit 1 on any difference)
"""
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import weighting_s83 as w  # noqa: E402

DOC = "NEEC_Paper_v2_0.md"
GEN = re.compile(r"(<!-- generated:(\w+) -->\n)(.*?)(<!-- /generated -->)", re.S)
CLASS = {"W": "reworded", "D": "clauses deleted", "I": "indicator named", "M": "restated", "N": "new", "U": "unchanged"}


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return f.read()


def layers():
    t = read("NEEC_Paper_v1_4.md").replace("\\", "")
    prem = re.findall(r"^### Premise (\d+): (.+?)\s*\n+\*\*Statement:\*\* (.+?)\s*\n", t, flags=re.M)
    core = re.findall(r"^### N(\d+)\. (.+?)\s*\n+\*\*Principle:\*\* (.+?)\s*\n", t, flags=re.M)
    assert len(prem) == 6 and len(core) == 14
    return ("\n\n".join(f"### Premise {n}: {a}\n\n**Statement:** {s}" for n, a, s in prem) + "\n",
            "\n\n".join(f"### N{n}. {a}\n\n**Principle:** {s}" for n, a, s in core) + "\n")


def table(head, align, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join(align) + "|"]
                     + ["| " + " | ".join(r) + " |" for r in rows]) + "\n"


def short(name):
    return name.split(" (")[0]


def joined(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def parts():
    vec, names = w.vectors("neec_corpus_v2.json")
    names = {c: short(n) for c, n in names.items()}
    alone = w.readings_alone(vec)
    out = {}
    out["premises"], out["core"] = layers()

    counts = {k: Counter(v[k] for v in vec.values()) for k in w.ORDER}
    out["criteria"] = table(
        ["Criterion", "Pass threshold", "Change from v1", "1.0", "0.5", "0.0"], ["---", "---", "---", "---:", "---:", "---:"],
        [[f"{c['id']} {c['name']}", c["definition"]["pass_threshold"], CLASS[c["revision"]["cls"]]]
         + [str(counts[c["id"]][s]) for s in (1.0, 0.5, 0.0)] for c in w.CRIT["criteria"]])

    tot = {c: sum(v.values()) for c, v in vec.items()}
    order = sorted(vec, key=lambda c: -tot[c])   # stable: ties keep the corpus's order
    rows = []
    for c in order:
        fails = sum(x == 0.0 for x in vec[c].values())
        rows.append([str(1 + sum(t > tot[c] for t in tot.values())), names[c], f"{tot[c]:.1f}"]
                    + [f"{sum(vec[c][k] for k in w.DOMAINS[d]):.1f}" for d in ("D1", "D2", "D3", "D4", "D5")]
                    + [str(fails), "Potentially Adequate" if fails <= 2 else "Partially Adequate" if fails <= 5
                       else "Structurally Inadequate"])
    out["standing"] = table(["Rank", "Entry", "Total of 29", "D1", "D2", "D3", "D4", "D5", "Failures", "Tier"],
                            ["---:", "---"] + ["---:"] * 7 + ["---"], rows)

    def first(v, weights):
        t, _, o = w.ranked(v, weights)
        lead = [c for c in order if t[c] == t[o[0]]]
        return lead, t[o[0]] - max(t[c] for c in o if c not in lead)

    plain = ("All criteria equal", "Material security (Domain 1) doubled", "Implementation viability (Domain 5) halved",
             "Automation and ecology (C1.4, C4.2) tripled")
    rows = []
    for label, sc in zip(plain, w.schemes().values()):
        cells = [label]
        for v in (vec, alone):
            lead, m = first(v, sc)
            cells.append(f"{joined([names[c] for c in lead])}, by {m:.2f}")
        rows.append(cells)
    cells = ["Each criterion removed in turn"]
    for v in (vec, alone):
        base, _ = first(v, w.schemes()["Equal (baseline)"])
        same = sum(first(v, {k: 0.0 if k == x else 1.0 for k in w.ORDER})[0] == base for x in w.ORDER)
        cells.append(f"the same {'entry' if len(base) == 1 else f'{len(base)} entries'} first in {same} of 29")
    rows.append(cells)
    out["robustness"] = table(["Test", "First on the scores as decided", "First on the readings alone"], ["---"] * 3, rows)

    src = re.search(r"<!-- generated:withwithout -->\n(.*?)<!-- /generated -->", read("NEEC_OwnerItems_s84.md"), re.S).group(1)
    body = [[x.strip() for x in ln.strip("|").split("|")] for ln in src.strip().split("\n")][2:]
    code = {n: c for c, n in w.vectors("neec_corpus_v2.json")[1].items()}
    for r in body:
        assert r[1].split()[0] == f"{tot[code[r[0]]]:.1f}", r[0]
        assert r[-1].split()[0] == f"{sum(alone[code[r[0]]].values()):.1f}", r[0]
    out["withwithout"] = table(
        ["Entry", "As decided", "Without C3.2's raise", "Without C1.2a's", "Without C2.5's", "Without C3.4's",
         "Without C3.4's for Integral and Ostrom", "Without C3.4's reductions", "Without C2.2's and C5.3's reductions",
         "Readings alone"], ["---"] + ["---:"] * 9, [[short(r[0])] + r[1:] for r in body])

    # the counts the prose quotes
    cells = Counter(x for v in vec.values() for x in v.values())
    assert (cells[1.0], cells[0.5], cells[0.0]) == (39, 522, 106)
    assert sum(counts[k][1.0] == 0 for k in w.ORDER) == 13
    dom = [(a, b) for a in vec for b in vec if a != b and all(vec[a][k] >= vec[b][k] for k in w.ORDER) and vec[a] != vec[b]]
    assert len(dom) == 24 and len(vec) - len({b for _, b in dom}) == 17
    assert max(sum(x == 1.0 for x in v.values()) for v in vec.values()) == 4
    return out


def main():
    gen = parts()
    old = read(DOC)
    assert {m.group(2) for m in GEN.finditer(old)} == set(gen), "the markers in the paper"
    new = GEN.sub(lambda m: m.group(1) + gen[m.group(2)] + m.group(4), old)
    if "--check" in sys.argv[1:]:
        if new != old:
            print(f"{DOC}: the generated parts differ from what the script generates")
            return 1
        print(f"{DOC}: {len(gen)} generated parts ({', '.join(sorted(gen))}) equal what the script generates")
        return 0
    with open(os.path.join(HERE, DOC), "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
    print(DOC)
    return 0


if __name__ == "__main__":
    sys.exit(main())
