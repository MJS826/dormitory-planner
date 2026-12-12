"""List changes to the office's issued room offers in a feasible plan."""
import argparse
import json
from pathlib import Path


def changes(scenario, plan):
    if plan["case_id"] != scenario["case_id"]:
        raise ValueError("Plan and input have different case IDs")
    by_year = {a["year"]: a["placements"] for a in plan["years"]}
    for autumn in scenario["years"]:
        for sid, old in autumn.get("offered", {}).items():
            new = by_year[autumn["year"]][sid]
            if new != old:
                beds = autumn["beds"].get(old, scenario["room_capacity"].get(old, 4))
                reason = "offered room closed" if beds == 0 else "offered room still open"
                yield dict(year=autumn["year"], student=sid, offered=old, assigned=new, observation=reason)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    print(json.dumps(list(changes(json.loads(args.input.read_bytes()), json.loads(args.plan.read_bytes()))), indent=2))
