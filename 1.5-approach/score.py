"""Weighted decision matrix for choosing an automation approach.

  python3 score.py scenario-a.yml

The YAML gives criteria weights (1-5) and each option's score per criterion (1-5).
Prints a ranked table and flags any option that scores 1 on a must-have criterion.
"""
import sys
import yaml


def rank(doc):
    weights = doc["weights"]
    must = set(doc.get("must_have", []))
    results = []
    for option, scores in doc["options"].items():
        missing = set(weights) - set(scores)
        if missing:
            raise SystemExit(f"{option}: no score for {sorted(missing)}")
        total = sum(weights[c] * scores[c] for c in weights)
        blocked = sorted(c for c in must if scores[c] <= 1)
        results.append((total, option, blocked))
    best = max(5 * sum(weights.values()), 1)
    return sorted(results, key=lambda r: (not r[2], r[0]), reverse=True), best


def main(path):
    doc = yaml.safe_load(open(path))
    results, best = rank(doc)
    print(f"Scenario: {doc['scenario']}\n")
    print(f"{'Option':36} {'Score':>7} {'% of max':>9}  Notes")
    for total, option, blocked in results:
        note = f"FAILS must-have: {', '.join(blocked)}" if blocked else ""
        print(f"{option:36} {total:7} {100 * total / best:8.0f}%  {note}")


if __name__ == "__main__":
    main(sys.argv[1])
