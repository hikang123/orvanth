"""Illustrative consent boundaries. No system access or enforcement."""
import argparse
import json


def review(grant, action):
    if not grant["active"]:
        return "pause", ["approval withdrawn"]
    changed = [k for k in ("purpose", "effect", "destination", "resource")
               if action.get(k) != grant[k]]
    if changed:
        return "ask", changed
    return "in scope", []


def examples():
    base = dict(purpose="summarize", effect="read", destination="local", resource="notes")
    grant = dict(base, active=True)
    cases = [
        ("Read the selected notes", grant, base, "in scope"),
        ("Read another folder", grant, dict(base, resource="all files"), "ask"),
        ("Send notes to a hosted model", grant,
         dict(base, destination="cloud", effect="upload"), "ask"),
        ("Use the notes to train a model", grant, dict(base, purpose="train"), "ask"),
        ("Proceed without destination evidence", grant, dict(base, destination=None), "ask"),
        ("Continue after cancellation", dict(grant, active=False), base, "pause"),
    ]
    for title, approval, action, expected in cases:
        decision, reasons = review(approval, action)
        if decision != expected:
            raise RuntimeError(title)
        yield dict(scenario=title, decision=decision, reasons=reasons)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    if parser.parse_args().json:
        print(json.dumps(list(examples()), indent=2))
    else:
        for case in examples():
            print(f"{case['decision']:9}  {case['scenario']}  {', '.join(case['reasons'])}")
