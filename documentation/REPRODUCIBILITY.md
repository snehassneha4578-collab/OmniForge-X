# OmniForge X — Reproducibility Guide

## 1. Project

OmniForge X — Cross-Domain Engineering Change Intelligence Model.

## 2. Environment

Operating system: Windows 11
Python version: 3.14.7
Backend: FastAPI
Benchmark: CEIB v1.0

Exact dependency versions should be recorded from the final
training and evaluation environment.

## 3. Project Setup

Create and use the Python virtual environment:

    py -3.14 -m venv .venv

Install dependencies using the project's verified dependency
manifest when it is finalized.

## 4. Benchmark Files

    data/benchmark/ceib_v1.json
    data/processed/ceib_blind_prompts.jsonl

The benchmark contains 20 scenarios.

## 5. Validation

Validate benchmark structure:

    .venv/Scripts/python.exe scripts/validate_ceib.py

Validate model predictions after generating the prediction file:

    .venv/Scripts/python.exe scripts/validate_predictions.py <prediction-file>

## 6. Evaluation

The rule-based baseline report is stored at:

    evaluation/reports/ceib_rule_baseline.json

The model comparison script is:

    scripts/compare_ceib_models.py

It requires prediction files from both the original base model
and trained OmniForge X model.

## 7. Fair Comparison Requirements

- Use the same CEIB scenario set.
- Use equivalent prompts and instructions.
- Do not include reference answers in model prompts.
- Store predictions separately.
- Apply the same scoring procedure.
- Report limitations and errors.

## 8. Training Reproducibility

Record the actual model, dataset version, training method,
configuration, run identifier, and checkpoint after verifying
the Adaption training result.

## 9. Current Status

Training is in progress.

Trained checkpoint and final model evaluation are pending.

No claim of model improvement has been established.
