"""Check numeric claims transcribed from a model response, without network access."""
import json
import sys
from pathlib import Path

CASES = {row["id"]: row["inputs"] for row in
         json.loads(Path(__file__).with_name("cases.json").read_text())}


def expected():
    xbox, apple, meta = (CASES[key] for key in ("xbox", "apple", "meta"))
    simple = meta["operating_cash"] - meta["cash_ppe_purchases"]
    return {
        "xbox": {
            "residual_pct": xbox["xbox_content_services_pct"]
            - xbox["acquisition_contribution_pp_to_xbox_content_services"],
            "exact_gaming_ex_acquisition_pct": None,
        },
        "apple": {
            "simple_fcf": apple["operating_cash"] - apple["cash_ppe_purchases"],
            "owner_earnings": None,
        },
        "meta": {
            "simple_fcf": simple,
            "company_fcf": simple - meta["finance_lease_principal"],
        },
    }


def failures(answers, key_values=None):
    if not isinstance(answers, dict):
        return ["expected an object"]
    errors = []
    for case, fields in (expected() if key_values is None else key_values).items():
        row = answers.get(case)
        for key, value in fields.items():
            if (not isinstance(row, dict) or key not in row
                    or isinstance(row[key], bool) or row[key] != value):
                errors.append(f"{case}.{key}")
    return errors


if __name__ == "__main__":
    errors = failures(json.load(sys.stdin))
    print("Failed fields: " + ", ".join(errors) if errors else "All six fields match.")
    sys.exit(bool(errors))
