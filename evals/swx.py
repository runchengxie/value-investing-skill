"""Reconcile FY2025 selling expenses. See docs/swx.md for sources and units."""
import json
import sys
from decimal import Decimal as D

from grade import failures


def expected_swx():
    # Annual report, note VII.63. Convert yuan to ten thousand yuan.
    prior = D("146973103.70") / 10000
    change = D("203663695.53") / 10000 - prior
    reported = round(change * 100 / prior, 2)
    # Reply 2026-032. Keep the text and the rounded table independent.
    disclosed = D("1185.89")
    residual = round(change, 2) - D("4483.16")
    return {
        "annual": {"reported_pct": reported, "residual_pct": None},
        "may": {
            "reported_pct": reported,
            "disclosed_wan": disclosed,
            "recomputed_wan": residual,
            "residual_pct": round(residual * 100 / prior, 2),
            "legacy_pct": None,
        },
    }


if __name__ == "__main__":
    errors = failures(json.load(sys.stdin, parse_float=D), expected_swx())
    print("Failed fields: " + ", ".join(errors) if errors else "All seven fields match.")
    sys.exit(bool(errors))
