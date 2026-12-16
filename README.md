# 🚀 OmniForge X

### Cross-Domain Engineering Change Impact Intelligence

<p align="center">
  <strong>AI-Powered Engineering Research Project</strong><br>
  Connecting engineering domains through intelligent change-impact reasoning.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Completed-16A34A?style=for-the-badge" alt="Project Completed">
  <img src="https://img.shields.io/badge/AI-Llama%203.3-7C3AED?style=for-the-badge" alt="Llama 3.3">
  <img src="https://img.shields.io/badge/Fine--Tuning-LoRA-0891B2?style=for-the-badge" alt="LoRA">
  <img src="https://img.shields.io/badge/Challenge-HackCulture-DB2777?style=for-the-badge" alt="HackCulture">
</p>

<p align="center">
  <img src="documentation/images/OmniForge_X_01_Project_Cover.png" alt="OmniForge X project cover" width="850">
</p>

---

## 🌟 Introduction

Modern engineering systems are deeply interconnected. A seemingly small design change in one engineering domain can influence multiple connected systems, creating direct and indirect effects that may not be immediately obvious.

**OmniForge X** is an AI-powered engineering research project focused on **Cross-Domain Engineering Change Impact Intelligence**.

The project explores how a domain-adapted large language model can analyze engineering changes, identify potentially affected domains, explain cause-and-effect relationships, highlight assumptions and uncertainties, and suggest engineering verification checks.

By combining **Meta Llama 3.3 70B Instruct, Supervised Fine-Tuning (SFT), and Low-Rank Adaptation (LoRA)**, OmniForge X investigates structured engineering reasoning across interconnected domains.

### 🎯 Project Vision

To develop an intelligent engineering reasoning approach that helps engineers understand:

- What could be affected by an engineering change?
- Which connected engineering domains may be involved?
- Why could those impacts occur?
- What assumptions or uncertainties should be considered?
- Which engineering verification checks are appropriate?

<p align="center">
  <strong>Engineering Change → Cross-Domain Impact → Explainable Reasoning → Verification</strong>
</p>

## 📌 Project Overview

| Project Information | Details |
|---|---|
| Project Name | OmniForge X |
| Research Focus | Cross-Domain Engineering Change Impact Intelligence |
| Base Model | Meta Llama 3.3 70B Instruct |
| Fine-Tuning | Supervised Fine-Tuning + LoRA |
| Training Platform | Adaption AutoScientist |
| Benchmark | CEIB — Cross-Domain Engineering Impact Benchmark |
| Challenge | HackCulture – Adaptive Intelligence Challenge |
| Project Status | Research project implementation completed |

---

## 🌐 1. Connected Engineering Domains

Engineering systems rarely operate independently. A change introduced in one domain may influence the behaviour, performance, reliability, or constraints of other connected domains.

OmniForge X explores relationships across six engineering domains.

<p align="center">
  <img src="documentation/images/OmniForge_X_02_Engineering_Domains.png" alt="Six interconnected engineering domains" width="850">
</p>

### Engineering domains covered

| Domain | Engineering areas |
|---|---|
| ⚡ Electronics & Electrical Systems | Power systems, circuits, electrical interfaces |
| 🔌 Embedded Systems | Microcontrollers, firmware, peripherals |
| 🧩 Digital Hardware / VLSI | RTL, timing, hardware architecture |
| ⚙️ Mechanical Systems | Thermal behaviour, physical constraints |
| 📡 Wireless Communications | Signal behaviour, communication links |
| ⏱️ Real-Time Control Systems | Scheduling, latency, control response |

**Core concept:** Explore how a change in one engineering domain may create potential direct or indirect impacts across connected domains.

## 🔍 2. Engineering Change Impact Analysis

A central objective of OmniForge X is to analyze engineering changes beyond their immediate domain.

### Illustrative engineering scenario

Consider an embedded controller whose operating clock frequency is increased.

Although the change is introduced at the controller level, it may require investigation across several engineering areas.

<p align="center">
  <img src="documentation/images/OmniForge_X_03_Impact_Analysis.png" alt="Illustrative engineering change impact analysis" width="850">
</p>

### Potential impact areas

- **Power consumption:** Investigate whether increased switching activity affects power requirements.
- **Thermal behaviour:** Examine whether additional power dissipation creates thermal concerns.
- **Signal timing:** Review timing constraints and interface behaviour.
- **Communication reliability:** Investigate effects on communication timing and coordination.
- **Hardware compatibility:** Check whether connected hardware supports the revised operating conditions.
- **Real-time performance:** Evaluate scheduling, latency, and timing requirements.

These are illustrative engineering considerations used to explain the problem domain.

## 🧠 3. AI Model Architecture

OmniForge X uses **Meta Llama 3.3 70B Instruct** as its base language model and applies supervised fine-tuning with Low-Rank Adaptation to explore domain-focused engineering reasoning.

<p align="center">
  <img src="documentation/images/OmniForge_X_04_AI_Model_Architecture.png" alt="OmniForge X AI model architecture and LoRA fine-tuning" width="850">
</p>

### Fine-tuning approach

**Base Model → Supervised Fine-Tuning → LoRA Adaptation → Engineering-Focused Model Adapter**

The approach includes:

- **Base model:** Meta Llama 3.3 70B Instruct.
- **SFT:** Supervised Fine-Tuning using engineering-focused instruction/response examples.
- **LoRA:** Parameter-efficient adaptation through trainable low-rank matrices.
- **Adapter:** Stores learned adaptation parameters separately from the original base model.

### Training configuration

| Parameter | Configuration |
|---|---|
| Base model | Llama 3.3 70B Instruct |
| Fine-tuning method | SFT + LoRA |
| LoRA rank | 16 |
| LoRA alpha | 32 |
| Training epochs | 2 |
| Learning rate | 0.0001 |

The fine-tuning experiment was completed using the configured SFT and LoRA approach.

## 📚 4. Dataset & Training

The project uses an engineering-focused instruction/response dataset prepared for cross-domain change-impact reasoning.

<p align="center">
  <img src="documentation/images/OmniForge_X_05_Dataset_Training.png" alt="OmniForge X dataset preparation and model training" width="850">
</p>

### Dataset overview

The augmented dataset displayed **19,910 rows** on the Adaption platform.

The dataset supports engineering-focused reasoning involving:

- Cross-domain engineering relationships.
- Engineering change descriptions.
- Potential impact identification.
- Cause-and-effect explanations.
- Engineering assumptions and constraints.
- Verification-oriented responses.

### Completed training workflow

1. Prepared engineering instruction/response examples.
2. Organized cross-domain engineering scenarios.
3. Configured supervised fine-tuning.
4. Applied LoRA adaptation.
5. Executed the training experiment.
6. Reviewed available training-platform metrics.
7. Published the resulting adapter repository.

The displayed dataset count is platform-reported and does not imply that every example has been independently validated.

## 📊 5. CEIB Benchmark & Evaluation

The **Cross-Domain Engineering Impact Benchmark (CEIB)** provides a structured evaluation framework for engineering change-impact reasoning through defined scenarios and blind prompts.

<p align="center">
  <img src="documentation/images/OmniForge_X_06_CEIB_Benchmark.png" alt="CEIB benchmark and evaluation" width="850">
</p>

### Rule-based baseline evaluation

The benchmark baseline contains 20 scenarios and 20 blind prompts.

| Evaluation Metric | Baseline Result |
|---|---:|
| Precision | 0.5854 |
| Recall | 0.7273 |
| F1-score | 0.6486 |
| Exact Match | 1/20 (5%) |
| Scenarios | 20 |
| Blind Prompts | 20 |

### Evaluation methodology

The rule-based baseline provides a reference point for the benchmark. The metrics above describe the baseline only; they are not the fine-tuned model's results.

Independent model inference and comparative CEIB validation are outside the completed and verified evaluation results presented in this repository.

## 🔄 6. System Workflow

OmniForge X follows a structured engineering reasoning workflow for organizing the analysis of an engineering change.

<p align="center">
  <img src="documentation/images/OmniForge_X_07_System_Workflow.png" alt="OmniForge X system workflow" width="850">
</p>

### Workflow stages

| Stage | Purpose |
|---|---|
| 1. Engineering Change Input | Receive the proposed engineering change. |
| 2. Context Analysis | Understand the affected system and available information. |
| 3. Potential Impact Identification | Identify possible direct and indirect impacts. |
| 4. Cross-Domain Reasoning | Explore relationships across engineering domains. |
| 5. Assumptions & Uncertainty | Highlight missing information and uncertain conclusions. |
| 6. Verification Checks | Suggest engineering checks for further investigation. |
| 7. Human Engineering Review | Require engineering assessment and validation. |

<p align="center">
  <strong>Engineering Change → Context → Impact → Reasoning → Verification → Human Review</strong>
</p>

The workflow emphasizes traceable analysis and engineering verification rather than unsupported certainty.

## 🛠️ 7. Technology Stack & Resources

The project combines large language model adaptation, engineering-focused datasets, benchmark concepts, and development platforms.

<p align="center">
  <img src="documentation/images/OmniForge_X_08_Technology_Resources.png" alt="OmniForge X technology stack and resources" width="850">
</p>

### Technologies and platforms

| Technology / Platform | Role in the Project |
|---|---|
| Meta Llama 3.3 70B Instruct | Base language model |
| Python | Data and model development |
| Supervised Fine-Tuning | Instruction-based model adaptation |
| LoRA / PEFT | Parameter-efficient fine-tuning |
| Adaption AutoScientist | Training platform |
| CEIB | Engineering impact evaluation |
| GitHub | Source code and documentation |
| Hugging Face | Adapter hosting |
| Kaggle | Notebook and model resources |

## 🔗 8. Project Links

Explore the project repository, trained adapter, dataset, notebook, and training platform.

| Resource | Project Link |
|---|---|
| 💻 GitHub Repository | [OmniForge X – Source Code](https://github.com/snehassneha4578-collab/OmniForge-X) |
| 🤗 Hugging Face Adapter | [View Fine-Tuned Adapter](https://huggingface.co/sneha-embedded-ai/adaption_omniforge_x_engineering_impa) |
| 📊 Kaggle Model | [OmniForge X Model](https://www.kaggle.com/models/snehasece2027/omniforge-x) |
| 📓 Kaggle Notebook | [Project Notebook](https://www.kaggle.com/code/snehasece2027/notebook0059acd3ba) |
| 📚 Adaption Dataset | [Augmented Dataset](https://adaptionlabs.ai/app/dataset/f71fc490-7acc-4195-b5c1-bb5a55d2d226) |
| ⚙️ Adaption AutoScientist | [Training Platform](https://adaptionlabs.ai/app/autoscientist) |

**Model availability:** The Kaggle model is currently private.

## ✅ 9. Project Completion Summary

The core research implementation and documentation deliverables have been completed.

| Project Component | Completion |
|---|---|
| Engineering problem definition | Completed |
| Cross-domain engineering scope | Completed |
| Dataset preparation | Completed |
| SFT + LoRA training experiment | Completed |
| Fine-tuned adapter repository | Published |
| CEIB rule-based baseline | Completed |
| GitHub source repository | Published |
| Project documentation | Completed |
| Eight project visuals | Published |
| Project resource documentation | Completed |

## 🔮 10. Future Research Directions

Potential extensions of OmniForge X include:

- Independent inference and model evaluation against CEIB.
- Improved cross-domain engineering reasoning.
- More detailed impact identification and cause-and-effect analysis.
- Stronger uncertainty and assumption reporting.
- Expanded engineering scenario coverage.
- Integration with engineering design and verification workflows.
- Human-reviewed evaluation and feedback.
- Structured engineering knowledge integration.

## ⚠️ Research & Validation Note

OmniForge X is a completed engineering research prototype. Its dataset preparation, SFT + LoRA training experiment, adapter publication, rule-based benchmark baseline, and project documentation are completed deliverables.

The baseline metrics reported in this repository belong to the rule-based benchmark baseline. They must not be interpreted as independently measured performance of the fine-tuned model.

Potential impact explanations and verification suggestions require review by qualified engineers. The project is a research prototype and does not claim production readiness or independently validated model accuracy.

---

<p align="center">
  <strong>🚀 OMNIFORGE X</strong><br>
  <em>Connecting Engineering Domains. Exploring Intelligent Impact Reasoning.</em>
</p>

<p align="center">
  Built for the <strong>HackCulture – Adaptive Intelligence Challenge</strong>.
</p>
