# OmniForge X — CEIB Baseline Evaluation Report

## 1. Purpose

The Cross-Domain Engineering Impact Benchmark (CEIB) evaluates
whether a system can identify engineering domains affected by
a proposed engineering modification.

## 2. Benchmark Details

- Benchmark: Cross-Domain Engineering Impact Benchmark
- Version: 1.0
- Scenarios: 20
- Evaluation type: Rule-based baseline
- Usage: Evaluation only

## 3. Verified Baseline Results

| Metric | Result |
|---|---:|
| Micro Precision | 0.5854 |
| Micro Recall | 0.7273 |
| Micro F1 | 0.6486 |
| Exact Matches | 1 / 20 |
| Exact Match Rate | 0.05 |

## 4. Observed Limitations

The baseline uses simple keyword-based rules.

The error inspection identified:
- Missed impacts across multiple engineering domains.
- Irrelevant domains included in some predictions.
- Weak performance on some power electronics and grounding scenarios.
- Limited ability to reason about indirect engineering effects.

## 5. Evaluation Limitations

These metrics measure domain-label overlap only.

They do not independently establish:
- Physical engineering correctness.
- Calculation accuracy.
- Safety or physical feasibility.
- Quality of verification recommendations.

The benchmark reference labels also require expert review.

## 6. Next Evaluation

The same 20 blind scenarios will be used to evaluate:

1. Original base model.
2. Trained OmniForge X model.

Both models must receive equivalent prompts and instructions.
Their predictions will be evaluated against the same CEIB reference labels.

## 7. Research Integrity

No improvement claim will be made until both model evaluations
are completed and their results are compared.

The rule-based baseline results are not trained-model results.
