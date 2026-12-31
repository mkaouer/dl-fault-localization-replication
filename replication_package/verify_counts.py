"""Recompute the counts reported in the paper from the coding data.

Run:  python verify_counts.py
Needs Python 3.8+ and no other packages. Exits with status 1 on any mismatch.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


studies = read("studies.csv")
pairs = read("evidence_map.csv")
loc = [s for s in studies if s["role"] == "localization"]


def split(value):
    return [v for v in value.split("; ") if v]


by_role = Counter(s["role"] for s in studies)
by_location = Counter(v for s in loc for v in split(s["location_category"]))
by_evidence = Counter(v for s in loc for v in split(s["evidence_category"]))
by_metric = Counter(s["metric_evaluates"] for s in loc)
by_tier = Counter(s["publication_tier"] for s in studies)

# (where in the paper, what, value stated in the paper, value recomputed)
checks = [
    ("Abstract", "studies coded", 21, len(studies)),
    ("Abstract", "localization studies", 18, by_role["localization"]),
    ("Conclusion", "diagnosis-only studies", 2, by_role["diagnosis"]),
    ("Conclusion", "comparison studies", 1, by_role["comparison"]),
    ("RQ1", "architecture or layer", 11, by_location["architecture/layer"]),
    ("RQ1", "neuron, pathway, or weight", 5, by_location["neuron/weight"]),
    ("RQ1", "configuration", 2, by_location["configuration"]),
    ("RQ1", "source statement", 2, by_location["source statement"]),
    ("RQ1", "data", 1, by_location["data"]),
    ("RQ1", "preprocessing", 1, by_location["preprocessing"]),
    ("RQ1", "deployment", 0, by_location["deployment"]),
    ("RQ2", "telemetry", 5, by_evidence["telemetry"]),
    ("RQ2", "mutation", 5, by_evidence["mutation"]),
    ("RQ2", "spectrum", 5, by_evidence["spectrum"]),
    ("RQ2", "learned", 4, by_evidence["learned"]),
    ("RQ2", "static rules", 2, by_evidence["static rules"]),
    ("RQ2", "verification", 1, by_evidence["verification"]),
    ("RQ2", "LLM", 1, by_evidence["LLM"]),
    ("RQ3", "metric compares every location", 10, by_metric["location"]),
    ("RQ3", "metric compares locations in part", 1, by_metric["partly location"]),
    ("RQ3", "indirect evidence", 5, by_metric["indirect"]),
    ("RQ3", "issue found", 1, by_metric["issue found"]),
    ("RQ3", "user study", 1, by_metric["user study"]),
    ("Section 4", "emerging tier", 5, by_tier["emerging"]),
]

bad = 0
for where, what, stated, found in checks:
    ok = stated == found
    bad += not ok
    print(f"{'ok ' if ok else 'BAD'}  {where:<11} {what:<36} paper {stated:>2}  data {found:>2}")

# The two files must agree on every study's locations and evidence.
for s in loc:
    mine = [p for p in pairs if p["id"] == s["id"]]
    for column, field in (("location", "location_category"), ("evidence", "evidence_category")):
        if {p[column] for p in mine} != set(split(s[field])):
            bad += 1
            print("BAD ", s["id"], column, "differs between the two files")
extra = {p["id"] for p in pairs} - {s["id"] for s in loc}
if extra:
    bad += 1
    print("BAD  non-localization studies in evidence_map.csv:", sorted(extra))

print(f"\n{len(checks)} counts checked, {bad} problem(s).")
sys.exit(1 if bad else 0)
