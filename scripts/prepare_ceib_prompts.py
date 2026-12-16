import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = ROOT / "data" / "benchmark" / "ceib_v1.json"
OUTPUT = ROOT / "data" / "processed" / "ceib_blind_prompts.jsonl"

with BENCHMARK.open("r", encoding="utf-8-sig") as file:
    benchmark = json.load(file)

scenarios = benchmark.get("scenarios", [])

if not scenarios:
    raise ValueError("No scenarios found in CEIB benchmark.")

records = []

for scenario in scenarios:
    scenario_id = scenario.get("id") or scenario.get("scenario_id")
    component = scenario.get("component", "")
    modification = scenario.get("modification", "")

    if not scenario_id or not component or not modification:
        raise ValueError("A scenario is missing its ID, component, or modification.")

    prompt = f"""
You are OmniForge X, a cross-domain engineering change intelligence model.

Analyze this proposed engineering change.

Component: {component}
Proposed modification: {modification}

Identify the engineering domains that may be affected. Distinguish direct impacts from conditional impacts. Explain the causal reasoning, state assumptions and uncertainties, and suggest practical verification checks.

Do not invent numerical results, specifications, or universal thresholds. If information is insufficient, state what is missing.

Return one valid JSON object with these fields:
- predicted_domains: array of domain names
- explanation: concise engineering reasoning
- assumptions: array of assumptions
- uncertainties: array of uncertainties
- verification_checks: array of checks

Use these domain names where applicable:
electrical_power, thermal, mechanical, embedded, digital_hardware, communications, signal_processing, real_time_control.

Return JSON only.
""".strip()

    records.append({
        "scenario_id": scenario_id,
        "prompt": prompt
    })

with OUTPUT.open("w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

with OUTPUT.open("r", encoding="utf-8") as file:
    saved_records = [json.loads(line) for line in file if line.strip()]

assert len(saved_records) == len(scenarios), "Saved prompt count does not match benchmark."
assert all(set(item.keys()) == {"scenario_id", "prompt"} for item in saved_records)

print("BLIND CEIB PROMPT PREPARATION")
print("-----------------------------")
print("Benchmark scenarios:", len(scenarios))
print("Prompts generated:", len(saved_records))
print("Reference answers included: No")
print("Expected domains included: No")
print("Verification reference labels included: No")
print("Output:", OUTPUT)

