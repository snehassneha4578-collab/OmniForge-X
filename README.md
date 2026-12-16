# 🚀 OmniForge X

### Cross-Domain Engineering Change Impact Intelligence

\<p align="center">
&#x20; \<strong>AI-Powered Engineering Research Project\</strong>\<br>
&#x20; Connecting engineering domains through intelligent change-impact reasoning.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/AI-Engineering%20Intelligence-7C3AED?style=for-the-badge](https://img.shields.io/badge/AI-Engineering%20Intelligence-7C3AED?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Model-Llama%203.3-2563EB?style=for-the-badge](https://img.shields.io/badge/Model-Llama%203.3-2563EB?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Fine--Tuning-LoRA-0891B2?style=for-the-badge](https://img.shields.io/badge/Fine--Tuning-LoRA-0891B2?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Challenge-HackCulture-DB2777?style=for-the-badge](https://img.shields.io/badge/Challenge-HackCulture-DB2777?style=for-the-badge)" />
\</p>

\<p align="center">
&#x20; \<img src="documentation/images/OmniForge_X_01_Project_Cover.png" alt="OmniForge X project cover" width="850"/>
\</p>

---

## 🌟 Introduction

Modern engineering systems are interconnected. A seemingly small design change in one domain can create unexpected consequences across embedded systems, electronics, digital hardware, wireless communications, mechanical systems, and real-time control.

**OmniForge X** is an AI-powered engineering research project designed to explore cross-domain engineering change impact analysis.

The project investigates how a fine-tuned large language model can reason about engineering changes, identify potential direct and indirect impacts, explain cause-and-effect relationships, distinguish assumptions from known information, and suggest appropriate engineering verification checks.

The objective is to support engineering analysis with structured, explainable reasoning—not to replace engineering expertise or validation.

## 🎯 Project Overview

| Attribute         | Details                                             |
| ----------------- | --------------------------------------------------- |
| Project           | OmniForge X                                         |
| Focus             | Cross-Domain Engineering Change Impact Intelligence |
| Base model        | Meta Llama 3.3 70B Instruct                         |
| Fine-tuning       | Supervised Fine-Tuning (SFT) + LoRA                 |
| Training platform | Adaption AutoScientist                              |
| Benchmark         | CEIB — Cross-Domain Engineering Impact Benchmark    |
| Challenge         | HackCulture – Adaptive Intelligence Challenge       |

### What does OmniForge X aim to do?

- Analyze an engineering change supplied as input.
- Identify potentially affected engineering domains.
- Trace direct and indirect impact relationships.
- Explain the reasoning behind potential impacts.
- Highlight assumptions, uncertainties, and missing information.
- Recommend engineering verification checks.
- Keep human engineering review as an essential part of the process.

## 🌐 1. Connected Engineering Domains

Engineering systems rarely operate independently. OmniForge X focuses on reasoning across six connected domains.

\<p align="center">
&#x20; \<img src="documentation/images/OmniForge_X_02_Engineering_Domains.png" alt="Six interconnected engineering domains" width="850"/>
\</p>

| Engineering domain         | Example area                             |
| -------------------------- | ---------------------------------------- |
| ⚡ Electronics & Electrical | Power, circuits, electrical interfaces   |
| 🔌 Embedded Systems        | Microcontrollers, firmware, peripherals  |
| 🧩 Digital Hardware / VLSI | RTL, timing, hardware architecture       |
| ⚙️ Mechanical Systems      | Thermal and physical constraints         |
| 📡 Wireless Communications | Signal behaviour and communication links |
| ⏱️ Real-Time Control       | Scheduling, latency, control response    |

The central objective is to understand how a change in one domain may influence connected domains.

## 🔍 2. Engineering Change Impact Analysis

Consider an illustrative engineering change: an increase in an embedded controller's clock frequency.

This change may require investigation of several connected engineering effects.

\<p align="center">
&#x20; \<img src="documentation/images/OmniForge_X_03_Impact_Analysis.png" alt="Illustrative cross-domain impact analysis" width="850"/>
\</p>

Potential areas for investigation include:

- Power consumption
- Thermal behaviour
- Signal timing
- Communication reliability
- Hardware compatibility
- Real-time performance

These are potential engineering considerations, not verified predictions from the trained model.

## 🧠 3. AI Model Architecture

OmniForge X uses Meta Llama 3.3 70B Instruct as its base model and explores domain-focused adaptation through supervised fine-tuning and Low-Rank Adaptation (LoRA).

\<p align="center">
&#x20; \<img src="documentation/images/OmniForge_X_04_AI_Model_Architecture.png" alt="OmniForge X model architecture and LoRA fine-tuning" width="850"/>
\</p>

### Training configuration

| Parameter          | Configuration          |
| ------------------ | ---------------------- |
| Base model         | Llama 3.3 70B Instruct |
| Fine-tuning method | SFT + LoRA             |
| LoRA rank          | 16                     |
| LoRA alpha         | 32                     |
| Training epochs    | 2                      |
| Learning rate      | 0.0001                 |

LoRA adapts selected model parameters through trainable low-rank adapter weights while retaining the base model.

## 📚 4. Dataset & Training

The project uses an engineering-focused instruction/response dataset prepared for cross-domain impact reasoning.

\<p align="center">
&#x20; \<img src="documentation/images/OmniForge_X_05_Dataset_Training.png" alt="Dataset preparation and model training" width="850"/>
\</p>

### Training workflow

1. Prepare engineering instruction/response examples.
2. Organize cross-domain engineering scenarios.
3. Configure supervised fine-tuning.
4. Apply LoRA adaptation.
5. Run the training experiment.
6. Review available training-platform metrics.
7. Plan independent benchmark evaluation.

The Adaption platform displayed 19,910 dataset rows for the augmented dataset. This is a platform-reported dataset count, not a claim that every row has been independently validated.

## 📊 5. CEIB Benchmark & Evaluation

The Cross-Domain Engineering Impact Benchmark (CEIB) is intended to assess engineering impact reasoning across defined scenarios and blind prompts.

\<p align="center">   \<img src="documentation/images/OmniForge_X_06_CEIB_Benchmark.png" alt="CEIB benchmark and evaluation status" width="850"/> \</p>

### Rule-based baseline results

| Metric        |  Baseline |
| ------------- | --------: |
| Precision     |    0.5854 |
| Recall        |    0.7273 |
| F1-score      |    0.6486 |
| Exact match   | 1/20 (5%) |
| Scenarios     |        20 |
| Blind prompts |        20 |

**Evaluation status:** The independent CEIB evaluation of the fine-tuned OmniForge X model is pending. The baseline results above must not be interpreted as the trained model's results.

## 🔄 6. System Workflow

The intended system workflow follows a structured engineering reasoning process.

\<p align="center">   \<img src="documentation/images/OmniForge_X_07_System_Workflow\.png" alt="OmniForge X engineering impact analysis workflow" width="850"/> \</p>

**Workflow overview**

`Engineering Change Input` → `Context Analysis` → `Potential Impact Identification` → `Cross-Domain Reasoning` → `Assumptions & Uncertainty` → `Verification Checks` → `Human Engineering Review`

The workflow emphasizes traceable reasoning and engineering verification rather than unsupported certainty.

## 🛠️ 7. Technology Stack & Project Resources

\<p align="center">
&#x20; \<img src="documentation/images/OmniForge_X_08_Technology_Resources.png" alt="OmniForge X technology stack and resources" width="850"/>
\</p>

| Technology / Platform       | Project role                   |
| --------------------------- | ------------------------------ |
| Meta Llama 3.3 70B Instruct | Base language model            |
| Python                      | Data and model development     |
| SFT                         | Supervised fine-tuning         |
| LoRA / PEFT                 | Parameter-efficient adaptation |
| Adaption AutoScientist      | Training platform              |
| CEIB                        | Engineering impact evaluation  |
| GitHub                      | Source code and documentation  |
| Hugging Face                | Adapter repository             |
| Kaggle                      | Notebook and model resources   |

## 🔗 8. Project Links

| Resource               | Link                                                                                           |
| ---------------------- | ---------------------------------------------------------------------------------------------- |
| GitHub Repository      | [OmniForge X](https://github.com/snehassneha4578-collab/OmniForge-X)                           |
| Hugging Face Adapter   | [View Adapter](https://huggingface.co/sneha-embedded-ai/adaption_omniforge_x_engineering_impa) |
| Kaggle Model           | [OmniForge X Model](https://www.kaggle.com/models/snehasece2027/omniforge-x)                   |
| Kaggle Notebook        | [Project Notebook](https://www.kaggle.com/code/snehasece2027/notebook0059acd3ba)               |
| Adaption Dataset       | [Augmented Dataset](https://adaptionlabs.ai/app/dataset/f71fc490-7acc-4195-b5c1-bb5a55d2d226)  |
| Adaption AutoScientist | [Training Platform](https://adaptionlabs.ai/app/autoscientist)                                 |

**Model availability:** The Kaggle model is currently private.

## 📌 9. Current Project Status

| Component                         | Status    |
| --------------------------------- | --------- |
| Dataset preparation               | Completed |
| SFT + LoRA training               | Completed |
| Adapter repository                | Available |
| Project documentation             | Published |
| CEIB rule-based baseline          | Completed |
| Independent model inference       | Pending   |
| Independent CEIB model evaluation | Pending   |

## 🔮 10. Future Scope

- Complete independent inference and CEIB evaluation.
- Improve cross-domain engineering reasoning.
- Evaluate impact identification and cause-effect explanations.
- Strengthen uncertainty and assumption reporting.
- Expand engineering scenario coverage.
- Explore integration with engineering design and verification workflows.
- Introduce human-reviewed evaluation and feedback.

## ⚠️ Research & Validation Note

OmniForge X is an engineering research prototype. Its potential impact explanations and verification suggestions require review by qualified engineers. Independent evaluation of the fine-tuned model is pending. No claim of production readiness or independently validated model accuracy is made.

---

\<p align="center">
&#x20; \<strong>OMNIFORGE X\</strong>\<br/>
&#x20; \<em>Connecting Engineering Domains. Exploring Intelligent Impact Reasoning.\</em>
\</p>

\<p align="center">
&#x20; Built for the HackCulture – Adaptive Intelligence Challenge.
\</p>
