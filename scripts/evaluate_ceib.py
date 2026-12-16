import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.impact_engine import analyze_change

BENCHMARK = ROOT / "data" / "benchmark" / "ceib_v1.json"
REPORT_DIR = ROOT / "evaluation" / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

DOMAIN_ALIASES = {
    "VLSI and Digital Hardware": "digital_hardware",
    "Embedded Systems": "embedded",
    "Communication Systems": "communications",
    "Electrical and Power": "electrical_power",
    "Electrical Engineering": "electrical_power",
    "Electrical and Electronics Engineering": "electrical_power",
    "Thermal Engineering": "thermal",
    "Mechanical Engineering": "mechanical",
    "Signal Processing": "signal_processing",
    "Real-Time Control Software": "real_time_control",
}


def normalize_domains(domains):
    return {
        DOMAIN_ALIASES.get(domain, domain)
        for domain in domains
    }


def safe_divide(numerator, denominator):
    return numerator / denominator if denominator else 0.0


with BENCHMARK.open("r", encoding="utf-8-sig") as file:
    benchmark = json.load(file)

results = []

total_tp = 0
total_fp = 0
total_fn = 0
exact_matches = 0

for scenario in benchmark["scenarios"]:

    prediction = analyze_change(
        component=scenario["component"],
        modification=scenario["modification"],
    )

    expected = normalize_domains(scenario["expected_domains"])
    predicted = normalize_domains(
        prediction["potentially_impacted_domains"]
    )

    true_positive = len(expected & predicted)
    false_positive = len(predicted - expected)
    false_negative = len(expected - predicted)

    precision = safe_divide(
        true_positive,
        true_positive + false_positive
    )

    recall = safe_divide(
        true_positive,
        true_positive + false_negative
    )

    f1 = safe_divide(
        2 * precision * recall,
        precision + recall
    )

    exact_match = expected == predicted

    total_tp += true_positive
    total_fp += false_positive
    total_fn += false_negative

    if exact_match:
        exact_matches += 1

    results.append({
        "scenario_id": scenario["id"],
        "component": scenario["component"],
        "expected_domains": sorted(expected),
        "predicted_domains": sorted(predicted),
        "true_positive": true_positive,
        "false_positive": false_positive,
        "false_negative": false_negative,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "exact_match": exact_match,
        "analysis_type": prediction["analysis_type"],
        "verification_checks": prediction["verification_checks"],
    })

micro_precision = safe_divide(
    total_tp,
    total_tp + total_fp
)

micro_recall = safe_divide(
    total_tp,
    total_tp + total_fn
)

micro_f1 = safe_divide(
    2 * micro_precision * micro_recall,
    micro_precision + micro_recall
)

report = {
    "benchmark": benchmark["benchmark_name"],
    "benchmark_version": benchmark["version"],
    "evaluation_type": "rule_based_baseline",
    "scenario_count": len(results),
    "metrics": {
        "micro_precision": round(micro_precision, 4),
        "micro_recall": round(micro_recall, 4),
        "micro_f1": round(micro_f1, 4),
        "exact_matches": exact_matches,
        "exact_match_rate": round(
            safe_divide(exact_matches, len(results)), 4
        ),
        "true_positive": total_tp,
        "false_positive": total_fp,
        "false_negative": total_fn,
    },
    "scenario_results": results,
    "limitations": [
        "This evaluates the rule-based engine, not the trained AI model.",
        "Domain labels are normalized using predefined aliases.",
        "Domain overlap does not prove engineering correctness.",
        "Verification-check quality and physical feasibility are not scored here.",
        "Reference labels require expert review before final research claims."
    ]
}

output_path = REPORT_DIR / "ceib_rule_baseline.json"

with output_path.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=2, ensure_ascii=False)

print("\nCEIB RULE-BASED BASELINE EVALUATION")
print("----------------------------------")
print("Scenarios evaluated:", len(results))
print("Micro precision:", report["metrics"]["micro_precision"])
print("Micro recall:", report["metrics"]["micro_recall"])
print("Micro F1:", report["metrics"]["micro_f1"])
print("Exact matches:", exact_matches, "/", len(results))
print("Exact match rate:", report["metrics"]["exact_match_rate"])

print("\nSCENARIO RESULTS")
for item in results:
    print(
        item["scenario_id"],
        "| F1:", item["f1_score"],
        "| Exact match:", item["exact_match"]
    )

print("\nReport saved to:", output_path)
print("\nIMPORTANT: These are rule-based baseline metrics,")
print("not trained-model performance or proof of AI improvement.")
