import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]

BASE_PREDICTIONS = ROOT / "evaluation/predictions/base_model/predictions.jsonl"
OMNI_PREDICTIONS = ROOT / "evaluation/predictions/omniforge_x/predictions.jsonl"
BASELINE_REPORT = ROOT / "evaluation/reports/ceib_rule_baseline.json"
OUTPUT = ROOT / "evaluation/comparisons/ceib_model_comparison.json"

def load_predictions(path):
    if not path.is_file():
        raise FileNotFoundError(f"Prediction file not found: {path}")

    results = {}

    with path.open(encoding="utf-8-sig") as file:
        for line in file:
            if not line.strip():
                continue
            item = json.loads(line)
            scenario_id = item["scenario_id"]

            if scenario_id in results:
                raise ValueError(f"Duplicate scenario: {scenario_id}")

            results[scenario_id] = set(item["predicted_domains"])

    return results

def calculate_metrics(expected, predicted):
    tp = fp = fn = exact = 0

    for scenario_id, expected_domains in expected.items():
        predicted_domains = predicted[scenario_id]
        tp += len(expected_domains & predicted_domains)
        fp += len(predicted_domains - expected_domains)
        fn += len(expected_domains - predicted_domains)

        if expected_domains == predicted_domains:
            exact += 1

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0.0
    )

    return {
        "micro_precision": round(precision, 4),
        "micro_recall": round(recall, 4),
        "micro_f1": round(f1, 4),
        "exact_matches": exact,
        "exact_match_rate": round(exact / len(expected), 4),
        "true_positive": tp,
        "false_positive": fp,
        "false_negative": fn,
    }

with BASELINE_REPORT.open(encoding="utf-8-sig") as file:
    baseline = json.load(file)

expected = {
    item["scenario_id"]: set(item["expected_domains"])
    for item in baseline["scenario_results"]
}

base = load_predictions(BASE_PREDICTIONS)
omni = load_predictions(OMNI_PREDICTIONS)

if set(base) != set(expected) or set(omni) != set(expected):
    raise ValueError("Both models must contain exactly the benchmark scenario IDs.")

base_metrics = calculate_metrics(expected, base)
omni_metrics = calculate_metrics(expected, omni)

report = {
    "benchmark": "CEIB",
    "scenario_count": len(expected),
    "rule_based_baseline": baseline["metrics"],
    "base_model": base_metrics,
    "omniforge_x": omni_metrics,
    "f1_change_vs_base_model": round(
        omni_metrics["micro_f1"] - base_metrics["micro_f1"], 4
    ),
    "f1_change_vs_rule_baseline": round(
        omni_metrics["micro_f1"] - baseline["metrics"]["micro_f1"], 4
    ),
    "interpretation": (
        "Positive F1 change indicates improvement on this benchmark; "
        "it does not independently prove physical engineering correctness."
    ),
}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)

print("CEIB MODEL COMPARISON")
print("---------------------")
print("Scenarios:", len(expected))
print("Base model F1:", base_metrics["micro_f1"])
print("OmniForge X F1:", omni_metrics["micro_f1"])
print("F1 change vs base:", report["f1_change_vs_base_model"])
print("F1 change vs rule baseline:", report["f1_change_vs_rule_baseline"])
print("Report:", OUTPUT)
