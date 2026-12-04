"""Evaluate one reviewed CCTV defect using the bundled rule table."""

import argparse
from decimal import Decimal
import json
from pathlib import Path
import re


RULES_PATH = Path(__file__).resolve().parents[1] / "references" / "rules.json"
RULES = json.loads(RULES_PATH.read_text(encoding="utf-8"))
DECIMAL_PERCENT = re.compile(r"-?[0-9]+(?:\.[0-9]+)?")


def result(status, reason, **details):
    return {"status": status, "reason": reason, "rule_version": RULES["version"], **details}


def evaluate(record):
    if not isinstance(record, dict) or not isinstance(record.get("defect_code"), str):
        return result("invalid_input", "defect_code_required")
    code = record["defect_code"]
    if code not in RULES["grades"][0]["scores"]:
        return result("unsupported", "defect_code_out_of_scope")

    percent = record.get(RULES["metric"])
    if percent is None:
        return result("needs_review", "section_loss_missing")
    if not isinstance(percent, str) or not DECIMAL_PERCENT.fullmatch(percent):
        return result("invalid_input", "decimal_percent_string_required")
    measurement = Decimal(percent)
    if not 0 <= measurement <= 100:
        return result("invalid_input", "section_loss_out_of_range")
    if measurement == 0:
        return result("needs_review", "zero_section_loss_requires_review")

    evidence = record.get("evidence")
    if not isinstance(evidence, dict) or evidence.get("kind") != "reviewed_measurement":
        return result("needs_review", "reviewed_measurement_required")
    evidence_ref = evidence.get("ref")
    if not isinstance(evidence_ref, str) or not evidence_ref.strip():
        return result("needs_review", "evidence_reference_required")

    matched = next(row for row in RULES["grades"] if measurement <= Decimal(row["upper"]))
    return result(
        "suggested", "matched_section_loss_interval",
        standard_ref=RULES["standard_ref"], defect_code=code, section_loss_pct=percent,
        evidence_ref=evidence_ref, grade=matched["grade"], score=matched["scores"][code],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON file containing one record")
    args = parser.parse_args()
    try:
        record = json.loads(args.input.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, ValueError):
        outcome = result("invalid_input", "unreadable_json")
    else:
        outcome = evaluate(record)
    print(json.dumps(outcome))
    return 2 if outcome["status"] == "invalid_input" else 0


if __name__ == "__main__":
    raise SystemExit(main())
