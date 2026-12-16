import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = ROOT / "data" / "benchmark" / "ceib_v1.json"

VALID_DOMAINS = {
    "electrical_power",
    "thermal",
    "mechanical",
    "embedded",
    "digital_hardware",
    "communications",
    "signal_processing",
    "real_time_control",
}

with BENCHMARK.open(encoding="utf-8-sig") as file:
    benchmark = json.load(file)

expected_ids = {
    item.get("id") or item.get("scenario_id")
    for item in benchmark["scenarios"]
}

if len(sys.argv) != 2:
    print("Usage: python validate_predictions.py <prediction_file.jsonl>")
    sys.exit(2)

prediction_file = Path(sys.argv[1])
if not prediction_file.is_absolute():
    prediction_file = ROOT / prediction_file

if not prediction_file.is_file():
    print("Prediction file not found:", prediction_file)
    sys.exit(2)

with prediction_file.open(encoding="utf-8-sig") as file:
    predictions = [
        json.loads(line)
        for line in file
        if line.strip()
    ]

required = {
    "scenario_id",
    "predicted_domains",
    "explanation",
    "assumptions",
    "uncertainties",
    "verification_checks",
}

errors = []
seen_ids = set()

for index, item in enumerate(predictions, start=1):
    missing = required - set(item)
    if missing:
        errors.append(f"Record {index}: missing fields {sorted(missing)}")
        continue

    scenario_id = item["scenario_id"]

    if scenario_id in seen_ids:
        errors.append(f"Duplicate scenario: {scenario_id}")
    seen_ids.add(scenario_id)

    if scenario_id not in expected_ids:
        errors.append(f"Unknown scenario: {scenario_id}")

    if not isinstance(item["predicted_domains"], list):
        errors.append(f"{scenario_id}: predicted_domains must be a list")
    else:
        invalid = set(item["predicted_domains"]) - VALID_DOMAINS
        if invalid:
            errors.append(f"{scenario_id}: invalid domains {sorted(invalid)}")

    for field in ("assumptions", "uncertainties", "verification_checks"):
        if not isinstance(item[field], list):
            errors.append(f"{scenario_id}: {field} must be a list")

    if not isinstance(item["explanation"], str):
        errors.append(f"{scenario_id}: explanation must be text")

missing_ids = expected_ids - seen_ids
if missing_ids:
    errors.append(f"Missing scenarios: {sorted(missing_ids)}")

print("PREDICTION VALIDATION")
print("---------------------")
print("Predictions:", len(predictions))
print("Expected scenarios:", len(expected_ids))
print("Unique scenarios:", len(seen_ids))
print("Validation errors:", len(errors))

for error in errors:
    print("ERROR:", error)

if errors:
    print("VALIDATION FAILED")
    sys.exit(1)

print("VALIDATION PASSED")
