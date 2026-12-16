# OmniForge X — CEIB Model Evaluation Protocol

## Objective
Compare the original base model with the trained OmniForge X model using the same CEIB benchmark.

## Benchmark
- File: data/benchmark/ceib_v1.json
- Scenarios: 20
- Purpose: evaluation only

## Evaluation procedure

1. Use the same scenario text for both models.
2. Do not include expected domain labels in model prompts.
3. Use the same prompt instructions for both models.
4. Save base-model predictions separately.
5. Save trained-model predictions separately.
6. Compare predicted domains against the benchmark reference labels.
7. Calculate precision, recall, F1 and exact-match rate.
8. Inspect incorrect predictions and engineering reasoning.

## Required prediction fields

- scenario_id
- predicted_domains
- explanation
- assumptions
- uncertainties
- verification_checks

## Important safeguards

- Do not include benchmark answers in evaluation prompts.
- Do not modify the original CEIB v1.0 during comparison.
- Do not claim improvement without results from both models.
- Domain prediction scores alone do not establish physical correctness.
- Review calculations, assumptions and safety implications separately.

## Current status

- Rule-based baseline: evaluated.
- Base-model evaluation: pending.
- Trained-model evaluation: pending Adaption training completion.
- Final comparison: pending.

