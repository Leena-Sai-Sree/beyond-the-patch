"""Recalculate case coverage from the published CSV files with Python 3."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def read(stem, date="2026-11-21"):
    with (DATA / f"{stem}-{date}.csv").open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def unit(row):
    return row["case_id"], row["source_id"]


def check(actual, expected):
    if actual != expected:
        raise ValueError(f"Found {actual}, expected {expected}")


def counts(rows, task):
    subset = [r for r in rows if r["category"] == task]
    actions = {r["case_id"] for r in subset if int(r["actionability"]) > 0}
    evidence = {r["case_id"] for r in subset if int(r["evidence_specificity"]) > 0}
    both = [r for r in subset if min(int(r["actionability"]), int(r["evidence_specificity"])) >= 2]
    return len(actions), len(evidence), len(both), len({r["case_id"] for r in both})


rows = read("pilot-records")
sources = read("pilot-source-register")
units = {unit(r) for r in sources}
tasks = [f"E{i}" for i in range(1, 8)]
check((len(rows), len(sources), len(units), len({r["cve"] for r in rows})), (259, 37, 37, 5))
check({(unit(r), r["category"]) for r in rows}, {(u, t) for u in units for t in tasks})
expected = [(5, 5, 14, 4), (4, 4, 18, 4), (5, 3, 12, 3), (3, 2, 4, 2),
            (3, 3, 5, 3), (5, 4, 14, 4), (2, 2, 2, 2)]
print("Task | action cases | evidence cases | paired records | paired cases")
for task, target in zip(tasks, expected):
    result = counts(rows, task)
    print(task, *result, sep=" | ")
    check(result, target)

retained = {unit(r) for r in sources if r["exact_raw_capture"] == "Retained"}
restricted = [r for r in rows if unit(r) in retained]
without_s010 = [r for r in rows if unit(r) != ("P3400", "S010")]
check((len(retained), len(restricted), len(without_s010)), (22, 154, 252))
check([counts(group, "E7")[1] for group in (rows, without_s010, restricted)], [2, 1, 0])
extra = read("expansion-source-observations", "2026-12-05")
check(len({r["cve"] for r in extra} - {r["cve"] for r in rows}), 20)
check(len(read("moveit-sensitivity-records")), 7)
print("Technical disposition evidence across the three source sets: 2, 1, 0 cases.")
