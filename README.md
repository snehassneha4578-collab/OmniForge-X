# OmniForge X

## Project Links

| Resource | Link |
|---|---|
| GitHub Repository | https://github.com/snehassneha4578-collab/OmniForge-X |
| Kaggle Model | https://www.kaggle.com/models/snehasece2027/omniforge-x |
| Hugging Face LoRA Adapter | https://huggingface.co/sneha-embedded-ai/adaption_omniforge_x_engineering_impa |
| Kaggle Demo Notebook | https://www.kaggle.com/code/snehasece2027/notebook0059acd3ba |
| Adaption Augmented Dataset | https://adaptionlabs.ai/app/dataset/f71fc490-7acc-4195-b5c1-bb5a55d2d226 |
| Adaption AutoScientist | https://adaptionlabs.ai/app/autoscientist |

**Model status:** LoRA training completed. Independent CEIB evaluation is pending. The Kaggle model is currently private.

---


### Cross-Domain Engineering Change Intelligence Model

OmniForge X is an AI research project designed to analyze
engineering modifications and identify their potential effects
across connected engineering domains.

## Problem

An engineering change in one area can affect several other areas.

For example, increasing an embedded controller clock frequency
may influence:
- Digital hardware timing
- Electrical power consumption
- Thermal behavior
- Communication timing
- Real-time software behavior

Understanding these connections is important for engineering
change analysis.

## Proposed Solution

OmniForge X aims to provide structured cross-domain impact
analysis, including:
- Potentially affected engineering domains
- Direct and indirect impacts
- Assumptions and uncertainties
- Verification recommendations
- Physical feasibility considerations

## Engineering Domains

- Electrical and Electronics
- VLSI and Digital Hardware
- Embedded Systems
- Signal Processing
- Communication Systems
- IoT and Sensors
- Mechanical and Thermal Engineering
- Real-Time Control Software

## Architecture

1. Engineering modification input
2. Cross-domain impact analysis
3. Potential impact identification
4. Assumption and uncertainty analysis
5. Verification recommendations
6. Structured output

## Benchmark

The Cross-Domain Engineering Impact Benchmark (CEIB) v1.0
contains 20 engineering scenarios.

The initial rule-based baseline achieved:

| Metric | Result |
|---|---:|
| Micro Precision | 0.5854 |
| Micro Recall | 0.7273 |
| Micro F1 | 0.6486 |
| Exact Match Rate | 0.05 |

These are rule-based baseline results, not trained-model results.

## Technology

- Python
- FastAPI
- Pydantic
- Adaption Labs training workflow
- JSON and JSONL evaluation datasets

## Project Status

Under active development.

- Initial backend: implemented
- Rule-based impact engine: implemented
- CEIB benchmark: created and structurally validated
- Baseline evaluation: completed
- Model training: in progress
- Trained-model evaluation: pending
- Frontend and public release: pending

## Documentation

- `documentation/MODEL_CARD.md`
- `documentation/REPRODUCIBILITY.md`
- `documentation/ceib_baseline_results.md`
- `documentation/ceib_model_evaluation_protocol.md`
- `documentation/ceib_evaluation_checklist.md`

## Research Integrity

No trained-model performance improvement is claimed until
the original base model and trained OmniForge X model have
been evaluated on the same blind benchmark.

## Disclaimer

OmniForge X is a research prototype. Its outputs require
independent engineering verification and must not be used
as the sole basis for safety-critical decisions.
