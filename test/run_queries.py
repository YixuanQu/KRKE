"""Run every query in ../queries against the ontology plus test data.

For each .rq file the header comments give the expected row counts:
  # Test data rows: N    expected rows on test/example-test-data.ttl
  # Bad data rows: N     expected rows on test/bad-test-data.ttl (negative queries only)

Results on the invented example data are written to test/results/*.csv.
Usage (from the repository root):  python3 test/run_queries.py
"""
import csv
import re
import sys
from pathlib import Path

from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY = ROOT / "ontology" / "imagery.ttl"
GOOD = ROOT / "test" / "example-test-data.ttl"
BAD = ROOT / "test" / "bad-test-data.ttl"
OUT = ROOT / "test" / "results"


def load(*files):
    g = Graph()
    for f in files:
        g.parse(f, format="turtle")
    return g


def expected(text, key):
    m = re.search(rf"^# {key}:\s*(\d+)\s*$", text, re.MULTILINE)
    return int(m.group(1)) if m else None


def main():
    good = load(ONTOLOGY, GOOD)
    bad = load(ONTOLOGY, BAD)
    OUT.mkdir(exist_ok=True)
    failures = 0
    for rq in sorted((ROOT / "queries").glob("*.rq")):
        text = rq.read_text(encoding="utf-8")
        checks = [("test data", good, expected(text, "Test data rows"))]
        if expected(text, "Bad data rows") is not None:
            checks.append(("bad data", bad, expected(text, "Bad data rows")))
        for label, graph, want in checks:
            result = graph.query(text)
            rows = [[str(v) if v is not None else "" for v in row] for row in result]
            ok = want is not None and len(rows) == want
            print(f"{'PASS' if ok else 'FAIL'}  {rq.name:45s} {label:9s} rows={len(rows)} expected={want}")
            failures += 0 if ok else 1
            if label == "test data":
                with open(OUT / f"{rq.stem}.csv", "w", newline="", encoding="utf-8") as fh:
                    w = csv.writer(fh)
                    w.writerow([f"?{v}" for v in result.vars])
                    w.writerows(rows)
    print("\nAll checks passed." if not failures else f"\n{failures} check(s) failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
