import json
from pathlib import Path

benchmark_path = Path(__file__).resolve().parents[1] / "data" / "benchmark" / "ceib_v1.json"

allowed_domains = {
    "VLSI and Digital Hardware",
    "Embedded Systems",
    "Communication Systems",
    "Electrical and Power",
    "Electrical and Electronics Engineering",
    "Electrical Engineering",
    "Thermal Engineering",
    "Mechanical Engineering",
    "Signal Processing",
    "Real-Time Control Software",
}

with benchmark_path.open("r", encoding="utf-8-sig") as file:
    benchmark = json.load(file)

scenarios = benchmark.get("scenarios", [])
required_fields = {
    "id",
    "component",
    "modification",
    "expected_domains",
    "verification_checks",
    "uncertainties",
}

errors = []
scenario_ids = []

for index, scenario in enumerate(scenarios, start=1):
    missing = required_fields - scenario.keys()

    if missing:
        errors.append(f"Scenario {index}: missing fields {sorted(missing)}")
        continue

    scenario_ids.append(scenario["id"])

    if not scenario["component"].strip():
        errors.append(f"Scenario {index}: empty component")

    if not scenario["modification"].strip():
        errors.append(f"Scenario {index}: empty modification")

    if not scenario["expected_domains"]:
        errors.append(f"Scenario {index}: no expected domains")

    if not scenario["verification_checks"]:
        errors.append(f"Scenario {index}: no verification checks")

    if not scenario["uncertainties"]:
        errors.append(f"Scenario {index}: no uncertainty notes")

    unknown = set(scenario["expected_domains"]) - allowed_domains
    if unknown:
        errors.append(f"Scenario {index}: unknown domains {sorted(unknown)}")

if len(scenarios) < 20:
    errors.append(f"Expected at least 20 scenarios; found {len(scenarios)}")

if len(scenario_ids) != len(set(scenario_ids)):
    errors.append("Duplicate scenario IDs found")

if benchmark.get("usage") != "evaluation_only":
    errors.append("Benchmark must be marked evaluation_only")

print("CEIB BENCHMARK VALIDATION")
print("------------------------")
print("Benchmark:", benchmark.get("benchmark_name"))
print("Version:", benchmark.get("version"))
print("Scenarios:", len(scenarios))
print("Unique IDs:", len(set(scenario_ids)))
print("Usage:", benchmark.get("usage"))

if errors:
    print("\nVALIDATION FAILED")
    for error in errors:
        print("-", error)
    raise SystemExit(1)

print("\nVALIDATION PASSED")
print("All benchmark scenarios have the required fields.")
