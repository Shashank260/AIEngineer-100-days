# AI Engineering & Software Engineering Journey (156 Topics)

Structured workspace for notes, notebooks, code, and projects across **AI Engineering (96)**, **Software Engineering (42)**, and **Projects & Interview Prep (18)**.

---

## Repository Structure

```text
AIJourney/
├── README.md                        # Master syllabus dashboard & revisit tracker
├── .gitignore
├── templates/
│   ├── topic-notes.md               # Note template with 30-second recap & self-check
│   └── project-readme.md            # Project template with scaling/cost defense notes
├── 01-ai-engineering/               # AI-01 through AI-13 (A01–A96)
├── 02-software-engineering/         # SWE-01 through SWE-05 (S01–S42)
└── 03-projects/                     # PRJ-01 through PRJ-02 (P01–P18)
```

### Status Legend & Spaced-Repetition Workflow
- `⬜ Todo` — Not started yet
- `🟨 Learning` — Currently reading/coding
- `🔁 Revisit` — First pass complete; scheduled for review (`+3d` → `+7d` → `+30d`)
- `✅ Solid` — Can explain clearly and implement from scratch

---

## Progress Summary

| Track | Modules | Completed (`✅` + `🔁`) | Total |
|---|---:|---:|---:|
| **AI Engineering (`A01`–`A96`)** | 13 | 3 | 96 |
| **Software Engineering (`S01`–`S42`)** | 5 | 1 | 42 |
| **Projects & Interview Prep (`P01`–`P18`)** | 2 | 0 | 18 |
| **Total** | **20** | **4** | **156** |

---

## Active Revisit Queue

Keep topics marked `🔁 Revisit` here so you never have to scan all 156 rows:

| ID | Topic | Notes & Code | Last Reviewed | Next Revisit | Focus Question |
|---|---|---|---|---|---|
| `S01` | Git workflow, branching and pull requests | [git_notes.md](02-software-engineering/SWE-01-engineering-practices/S01-git-workflow/git_notes.md) | 2026-12-13 | 2026-12-20 | Rebase vs merge & detached `HEAD` recovery |
| `A01` | What an LLM Actually Is | [LLM_basics.md](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/LLM_basics.md) | 2026-12-14 | 2026-12-21 | Training vs inference loop & logits → softmax |
| `A02` | Tokenization: tokens, token IDs, cost and latency | [transformer-01.ipynb](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/transformer-01.ipynb) | 2026-12-14 | 2026-12-21 | Subword tokenization & embedding lookup shapes |
| `A03` | Inside an LLM: Embeddings, Attention & Transformers | [LLM_basics.md](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/LLM_basics.md) · [Transformer-2.ipynb](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/Transformer-2.ipynb) | 2026-12-14 | 2026-12-21 | Scaled dot-product attention & positional encoding |

---

## 1. AIE — AI Engineering (`96` topics, `13` modules)

<details open>
<summary><strong>AI-1 — LLM 101 / LLM 101 ಮೂಲಭೂತ (9 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A01` | `M1.1` | What an LLM Actually Is | 🔁 Revisit | [LLM_basics.md](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/LLM_basics.md) | 2026-12-14 | 2026-12-21 |
| `A02` | `M1.2` | Tokenization: tokens, token IDs, cost and latency | 🔁 Revisit | [transformer-01.ipynb](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/transformer-01.ipynb) | 2026-12-14 | 2026-12-21 |
| `A03` | `M1.3` | Inside an LLM: Embeddings, Attention & Transformers | 🔁 Revisit | [LLM_basics.md](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/LLM_basics.md) · [Transformer-2.ipynb](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/Transformer-2.ipynb) | 2026-12-14 | 2026-12-21 |
| `A04` | `M1.4` | How LLMs Learn: Pretraining and Post-Training (SFT, RLHF, RLAIF) | ⬜ Todo | — | — | — |
| `A05` | `M1.5` | How LLM Inference Works: Prefill, Decode, TTFT and KV Caching | 🟨 Learning | [Transformer-2.ipynb](01-ai-engineering/AI-01-llm-101/A01-A03-llm-and-transformers/Transformer-2.ipynb) | — | — |
| `A06` | `M1.6–M1.7` | Sampling Parameters, Output Limits & Reasoning Models | ⬜ Todo | — | — | — |
| `A07` | `M1.8–M1.9` | Context Windows, Capabilities & Failure Modes | ⬜ Todo | — | — | — |
| `A08` | `M1.10` | Understanding the Model Landscape (Open vs. Closed & Licensing) | ⬜ Todo | — | — | — |
| `A09` | `M1.11–M1.12` | Benchmarks, Leaderboards & Choosing the Right Model | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-2 — Working with LLM APIs / LLM API ಜೊತೆ ನಿರ್ಮಾಣ (9 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A10` | `M2.1–M2.2` | API Calls, Conversation State & Streaming Responses | ⬜ Todo | — | — | — |
| `A11` | `M2.3` | LangChain Fundamentals & Local Open-Source LLMs (Ollama / Quantization) | ⬜ Todo | — | — | — |
| `A12` | `M2.4` | Structured Outputs: Pydantic Schemas, Validation & Repair | ⬜ Todo | — | — | — |
| `A13` | `M2.5–M2.6` | Function / Tool Calling, Good Tool Design & Execution Loops | ⬜ Todo | — | — | — |
| `A14` | `M2.7` | Multi-Step LLM Workflows: Sequential, Routing & Parallel Execution | ⬜ Todo | — | — | — |
| `A15` | `M2.8–M2.9` | Async Concurrency, Batching, Retries, Timeouts & Provider Fallbacks | ⬜ Todo | — | — | — |
| `A16` | `M2.10` | Cost, Usage & Observability: Telemetry, Logging & LangSmith | ⬜ Todo | — | — | — |
| `A17` | `M2.11` | Comparing Orchestration Frameworks (LangChain, LlamaIndex, LangGraph, DSPy) | ⬜ Todo | — | — | — |
| `A18` | `M2.12` | Capstone — Streaming Tool-Using Assistant *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-3 — Prompt Engineering / ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A19` | `M3.1–M3.2` | Prompt Anatomy, Zero-Shot & Few-Shot Prompting | ⬜ Todo | — | — | — |
| `A20` | `M3.3–M3.5` | Reasoning, System Prompts, Output Control & Behavioral Guardrails | ⬜ Todo | — | — | — |
| `A21` | `M3.6–M3.7` | Prompt Reliability, Test Datasets, Versioning, Cost & Caching | ⬜ Todo | — | — | — |
| `A22` | `M3.8` | Prompt Injection Basics | ⬜ Todo | — | — | — |
| `A23` | `M3.7` | DSPy and Automatic Prompt Optimization *(Optional)* | ⬜ Todo | — | — | — |
| `A24` | `M3.9` | Capstone — Optimize a Real Prompt *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-4 — RAG / RAG (13 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A25` | `M4.1` | Data Ingestion & Complex Document Parsing (PDF, OCR, Unstructured, Docling) | ⬜ Todo | — | — | — |
| `A26` | `M4.2` | Chunking Strategies: Fixed, Recursive, Structural & Semantic | ⬜ Todo | — | — | — |
| `A27` | `M4.3–M4.4` | Embeddings Fundamentals, Model Selection & Similarity Search | ⬜ Todo | — | — | — |
| `A28` | `M4.5` | Vector Databases & ANN Search (pgvector / Qdrant) | ⬜ Todo | — | — | — |
| `A29` | `M4.6` | Sparse & Hybrid Retrieval: BM25 and Reciprocal Rank Fusion | ⬜ Todo | — | — | — |
| `A30` | `M4.7` | Capstone — Build a Hybrid Search Engine *(Capstone)* | ⬜ Todo | — | — | — |
| `A31` | `M4.8` | RAG Architecture & When to Use It | ⬜ Todo | — | — | — |
| `A32` | `M4.9` | Baseline RAG from Scratch & Context Assembly | ⬜ Todo | — | — | — |
| `A33` | `M4.10–M4.11` | Reranking (Cross-Encoders), Query Transformation & RAG-Fusion | ⬜ Todo | — | — | — |
| `A34` | `M4.12` | Grounding, Citations & Abstention | ⬜ Todo | — | — | — |
| `A35` | `M4.13` | Advanced RAG Variants (CRAG, Self-RAG, Multi-Hop) & Text-to-SQL | ⬜ Todo | — | — | — |
| `A36` | `M4.13–M4.14` | RAG Frameworks (LlamaIndex / LangChain) & Graph RAG Concepts | ⬜ Todo | — | — | — |
| `A37` | `M4.15` | Capstone — Deploy an Advanced RAG Application *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-5 — LLM Evaluations / ಮೌಲ್ಯಮಾಪನ (7 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A38` | `M7.1–M7.2` | LLM Evaluations Intro, Paradigms & Golden Datasets | ⬜ Todo | — | — | — |
| `A39` | `M7.2` | LLM-as-a-Judge & Judge Reliability | ⬜ Todo | — | — | — |
| `A40` | `M7.3` | Offline vs. Online Evaluations | ⬜ Todo | — | — | — |
| `A41` | `M7.4–M7.5` | Model Benchmarks, Leaderboards & Benchmark Evolution (MMLU to HLE) | ⬜ Todo | — | — | — |
| `A42` | `M7.6` | Custom Model Evaluations (Like-for-Like Task Evals) | ⬜ Todo | — | — | — |
| `A43` | `M7.8` | RAG Evals: Recall@K, Faithfulness, RAGAS & DeepEval | ⬜ Todo | — | — | — |
| `A44` | `M7.7` | Building an Eval Suite & CI/CD Regression Testing | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-6 — AI Security / AI ಭದ್ರತೆ (5 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A45` | `M8.1–M8.2` | AI Threat Model, Prompt Injection & Data Exfiltration | ⬜ Todo | — | — | — |
| `A46` | `M8.3` | Jailbreaks, Guardrails & Moderation | ⬜ Todo | — | — | — |
| `A47` | `M8.5–M8.6` | RAG Security, Access Control, Data Privacy, PII & Secrets Hygiene | ⬜ Todo | — | — | — |
| `A48` | `M8.7–M8.8` | Red Teaming AI Systems & Responsible AI Governance (EU AI Act / India DPDP) | ⬜ Todo | — | — | — |
| `A49` | `M8.9` | Capstone — Red-Team & Secure an Agentic RAG App *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-7 — AI Agents / AI ಏಜೆಂಟ್‌ಗಳು (8 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A50` | `M5.1–M5.2` | Agent Fundamentals, ReAct Loop, Planning & Reflection | ⬜ Todo | — | — | — |
| `A51` | `M5.3` | Tools for Agents & Connecting RAG as a Tool | ⬜ Todo | — | — | — |
| `A52` | `M5.4` | MCP (Model Context Protocol): Servers, Clients, Testing & Auth | ⬜ Todo | — | — | — |
| `A53` | `M5.7` | Building Agents with LangGraph: State, Nodes, Edges & Cycles | ⬜ Todo | — | — | — |
| `A54` | `M5.7` | LangGraph Checkpointing, Persistence & Human-in-the-Loop | ⬜ Todo | — | — | — |
| `A55` | `M5.6` | Multi-Agent Architectures & A2A vs. MCP | ⬜ Todo | — | — | — |
| `A56` | `M5.9–M5.10` | Agent Reliability, UX, Failure Recovery & Framework Comparison | ⬜ Todo | — | — | — |
| `A57` | `M5.11` | Capstone — Build a Production-Style Agent *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-8 — Context Engineering and Memory / ಕಾಂಟೆಕ್ಸ್ಟ್ ಮತ್ತು ಮೆಮೊರಿ (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A58` | `M6.1–M6.2` | Context Budgets, Selection & Assembly | ⬜ Todo | — | — | — |
| `A59` | `M6.3 & M6.5` | Compression, Compaction & Long-Context Strategies | ⬜ Todo | — | — | — |
| `A60` | `M5.5 & M6.4` | Agent Memory Basics, State & External Offloading | ⬜ Todo | — | — | — |
| `A61` | `M6.6–M6.7` | Tool Context Management & Prefix Caching Efficiency | ⬜ Todo | — | — | — |
| `A62` | `M6.8` | Harness Engineering (Loops, Permissions & Durable Artifacts) | ⬜ Todo | — | — | — |
| `A63` | `M6.9` | Capstone — Context-Managed Long-Horizon Agent *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-9 — Agent Evaluation and Security / ಏಜೆಂಟ್ ಮೌಲ್ಯಮಾಪನ ಮತ್ತು ಭದ್ರತೆ (2 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A64` | `M7.9` | Agent Evals: Trajectories, Tool Accuracy & Failure Recovery | ⬜ Todo | — | — | — |
| `A65` | `M5.8 & M8.4` | Agent & Tool Security: Sandboxing, Approval Gates & MCP Red-Teaming | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-10 — LLMOps and AI System Design / LLMOps ಮತ್ತು AI ಸಿಸ್ಟಮ್ ಡಿಸೈನ್ (12 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A66` | `M9.1–M9.2` | AI System Design Framework & Context/Knowledge Architecture | ⬜ Todo | — | — | — |
| `A67` | `M9.3–M9.5` | Model Routing, Latency Optimization & Caching Architecture | ⬜ Todo | — | — | — |
| `A68` | `M9.6–M9.8` | Reliability, Pipeline Orchestration, Monitoring & Feedback Loops | ⬜ Todo | — | — | — |
| `A69` | `M9.9–M9.10` | Capstone — AI System Design Case Studies & Architecture Doc *(Capstone)* | ⬜ Todo | — | — | — |
| `A70` | `M10.1–M10.2` | What LLMOps Adds & Preparing Apps for Production | ⬜ Todo | — | — | — |
| `A71` | `M10.3` | Experiment Tracking & Prompt Versioning (MLflow & Langfuse) | ⬜ Todo | — | — | — |
| `A72` | `M10.4–M10.5` | CI Evaluation Release Gates (DeepEval) & Runtime Guardrails | ⬜ Todo | — | — | — |
| `A73` | `M10.6` | Application Serving & Containerization (FastAPI SSE, UI, Docker Compose) | ⬜ Todo | — | — | — |
| `A74` | `M10.8` | Deployment on AWS: EC2, IAM, Secrets Manager, CodeDeploy & ALB | ⬜ Todo | — | — | — |
| `A75` | `M10.9–M10.10` | Monitoring (Prometheus/Grafana/Langfuse), Incidents & Rollbacks | ⬜ Todo | — | — | — |
| `A76` | `M10.11` | Capstone — LLMOps Project *(Capstone)* | ⬜ Todo | — | — | — |
| `A77` | `M11.6` | Self-Hosting Open Models: vLLM, Quantization & GPU Sizing *(Optional)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-11 — Managed AI Platforms / ಮ್ಯಾನೇಜ್ಡ್ AI ಪ್ಲಾಟ್‌ಫಾರ್ಮ್‌ಗಳು (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A78` | `M11.1–M11.2` | Model Consumption Modes & Cloud Platforms (Bedrock, Vertex, Azure) | ⬜ Todo | — | — | — |
| `A79` | `M11.3–M11.4` | Identity, Networking, Tenancy, Regions & India Compliance | ⬜ Todo | — | — | — |
| `A80` | `M11.5–M11.6` | Capacity, Quotas, Cost & Open-Weight Platforms (HF, Together, Modal) | ⬜ Todo | — | — | — |
| `A81` | `M11.7` | Model Routers & LLM Gateways (OpenRouter, Portkey, LiteLLM) | ⬜ Todo | — | — | — |
| `A82` | `M11.8–M11.9` | Managed Building Blocks (Build vs. Buy), Portability & Migration | ⬜ Todo | — | — | — |
| `A83` | `M11.10` | Capstone — Deploy on a Managed Platform *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-12 — Multimodal 101: Beyond Text / ಮಲ್ಟಿಮೋಡಲ್ 101 (7 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A84` | `M12.1–M12.3` | Multimodal Foundations, Vision Tokens, Capabilities & Failure Modes | ⬜ Todo | — | — | — |
| `A85` | `M12.4` | Vision: Documents, Charts & Visual RAG | ⬜ Todo | — | — | — |
| `A86` | `M12.5 & M12.9` | Image/Video Generation & Video Understanding *(Optional)* | ⬜ Todo | — | — | — |
| `A87` | `M12.6–M12.8` | Audio Tokens, STT/TTS (Whisper) & Real-Time Voice Interactions | ⬜ Todo | — | — | — |
| `A88` | `M12.10` | Multimodal Embeddings & Cross-Modal Search (CLIP / SigLIP) | ⬜ Todo | — | — | — |
| `A89` | `M12.11–M12.12` | Evaluating Multimodal Systems, Cost, Latency & Architecture | ⬜ Todo | — | — | — |
| `A90` | `M12.13` | Capstone — Ship a Multimodal Build *(Capstone)* | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>AI-13 — Fine-Tuning / ಫೈನ್-ಟ್ಯೂನಿಂಗ್ (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `A91` | `M13.1–M13.2` | Should You Fine-Tune? & Data Curation for Fine-Tuning | ⬜ Todo | — | — | — |
| `A92` | `M13.3–M13.4` | Supervised Fine-Tuning (TRL), LoRA & QLoRA (PEFT, Unsloth, Axolotl) | ⬜ Todo | — | — | — |
| `A93` | `M13.5–M13.7` | Preference Tuning (DPO), Reinforcement Fine-Tuning (RFT) & Distillation *(Optional)* | ⬜ Todo | — | — | — |
| `A94` | `M13.8` | Evaluating Fine-Tunes Against Prompted Baselines | ⬜ Todo | — | — | — |
| `A95` | `M13.9` | Serving the Adapter: Merging, Multi-LoRA vLLM & Ollama Export *(Optional)* | ⬜ Todo | — | — | — |
| `A96` | `M13.10` | Capstone — A LoRA That Beats a Prompted Baseline *(Capstone)* | ⬜ Todo | — | — | — |

</details>

---

## 2. SWE — Software Engineering (`42` topics, `5` modules)

<details open>
<summary><strong>SWE-1 — Engineering Practices / ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸ (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `S01` | `M0.5` | Git workflow, branching and pull requests | 🔁 Revisit | [git_notes.md](02-software-engineering/SWE-01-engineering-practices/S01-git-workflow/git_notes.md) | 2026-12-13 | 2026-12-20 |
| `S02` | `M0.1` | Project structure, dependency management and configuration | ⬜ Todo | — | — | — |
| `S03` | `M0.1` | Testing with pytest: unit tests, fixtures and mocking | ⬜ Todo | — | — | — |
| `S04` | `M0.1` | Type hints, linting, formatting and pre-commit hooks | ⬜ Todo | — | — | — |
| `S05` | `M0.1` | Async Python and concurrency in practice | ⬜ Todo | — | — | — |
| `S06` | `M0.6` | AI-Assisted Software Development | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>SWE-2 — Backend Depth / ಬ್ಯಾಕೆಂಡ್ ಆಳ (10 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `S07` | `M0.2` | API design: REST conventions, idempotency, pagination and error formats | ⬜ Todo | — | — | — |
| `S08` | `M0.3` | Building APIs with FastAPI: routes, validation, DI, logging and error handling | ⬜ Todo | — | — | — |
| `S09` | `M0.3` | Profiling basics and performance thinking | ⬜ Todo | — | — | — |
| `S10` | `M0.4` | Data & persistence basics: SQL and PostgreSQL | ⬜ Todo | — | — | — |
| `S11` | `M0.4` | Migrations and async SQLAlchemy | ⬜ Todo | — | — | — |
| `S12` | `M0.2` | Authentication and authorization: JWT, sessions and roles | ⬜ Todo | — | — | — |
| `S13` | `M0.4` | Background jobs and task queues | ⬜ Todo | — | — | — |
| `S14` | `M0.4` | Redis: caching and rate limiting | ⬜ Todo | — | — | — |
| `S15` | `M0.3` | Streaming with SSE and WebSockets, and file uploads | ⬜ Todo | — | — | — |
| `S16` | `M0.3` | API security basics: OWASP top risks | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>SWE-3 — Design Principles / ವಿನ್ಯಾಸ ತತ್ವಗಳು (4 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `S17` | `M0.3` | SOLID and dependency injection | ⬜ Todo | — | — | — |
| `S18` | `M0.3` | Backend patterns: repository, strategy and adapter | ⬜ Todo | — | — | — |
| `S19` | `M0.3` | Layered architecture and clean boundaries | ⬜ Todo | — | — | — |
| `S20` | `M0.3` | Design docs and architecture decision records | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>SWE-4 — System Design / ಸಿಸ್ಟಮ್ ಡಿಸೈನ್ (10 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `S21` | `M9.1` | Requirements and capacity estimation: QPS, storage and token cost | ⬜ Todo | — | — | — |
| `S22` | `M9.4` | Stateless services and load balancing | ⬜ Todo | — | — | — |
| `S23` | `M9.2` | Databases: choosing, replication and sharding concepts | ⬜ Todo | — | — | — |
| `S24` | `M9.5` | Caching layers and CDNs | ⬜ Todo | — | — | — |
| `S25` | `M9.7` | Queues and event-driven design | ⬜ Todo | — | — | — |
| `S26` | `M9.6` | Reliability: timeouts, retries and circuit breakers | ⬜ Todo | — | — | — |
| `S27` | `M9.6` | Consistency, CAP and trade-offs | ⬜ Todo | — | — | — |
| `S28` | `M9.8` | Observability: logs, metrics, traces and SLOs | ⬜ Todo | — | — | — |
| `S29` | `M9.9` | Case study: design a RAG service | ⬜ Todo | — | — | — |
| `S30` | `M9.9` | Case study: design an agent platform | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>SWE-5 — Deployment and Operations / ಡೆಪ್ಲಾಯ್ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆ (12 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `S31` | `M0.7` | Linux, networking, DNS, TLS and reverse proxies | ⬜ Todo | — | — | — |
| `S32` | `M0.7` | Containers & deployment: Docker images, multi-stage builds and compose | ⬜ Todo | — | — | — |
| `S33` | `M0.7` | Deploy to a VM end to end with public URL and secrets | ⬜ Todo | — | — | — |
| `S34` | `M0.7` | Deploy to a managed container platform | ⬜ Todo | — | — | — |
| `S35` | `M0.8` | Capstone — Ship a No-AI REST Service *(Capstone)* | ⬜ Todo | — | — | — |
| `S36` | `M10.7` | CI with GitHub Actions | ⬜ Todo | — | — | — |
| `S37` | `M10.7` | CD, environments and secrets | ⬜ Todo | — | — | — |
| `S38` | `M10.8` | Production database: backups and restore drills | ⬜ Todo | — | — | — |
| `S39` | `M10.8` | Safe releases: canary deployments and rollback | ⬜ Todo | — | — | — |
| `S40` | `M10.9` | Monitoring, alerting and runbooks | ⬜ Todo | — | — | — |
| `S41` | `M10.10` | Incident handling and postmortems | ⬜ Todo | — | — | — |
| `S42` | `M10.8` | Cost control, infrastructure as code intro and Kubernetes concepts *(Optional)* | ⬜ Todo | — | — | — |

</details>

---

## 3. Projects & Interview Prep — PRJ (`18` topics, `2` modules)

<details open>
<summary><strong>PRJ-1 — Portfolio Projects / ಪೋರ್ಟ್‌ಫೋಲಿಯೋ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳು (7 topics)</strong></summary>

| ID | Ref | Project | Status | Repo / Docs | Last Updated | Focus |
|---|---|---|---|---|---|---|
| `P01` | `P14.1` | Document Q&A platform (Level 4 RAG + FastAPI + evals) | ⬜ Todo | — | — | — |
| `P02` | `P14.2` | Resume <-> JD screening agent | ⬜ Todo | — | — | — |
| `P03` | `P14.3` | Multi-agent research report system (LangGraph) | ⬜ Todo | — | — | — |
| `P04` | `P14.4` | MCP server for a real tool | ⬜ Todo | — | — | — |
| `P05` | `P14.5` | Monitored production API (LLMOps + Auth + DB + CI) | ⬜ Todo | — | — | — |
| `P06` | `P14.6` | Voice or multimodal build | ⬜ Todo | — | — | — |
| `P07` | `P14.7` | Portfolio & positioning: case studies, repos & demos | ⬜ Todo | — | — | — |

</details>

<details>
<summary><strong>PRJ-2 — Interview Preparation / ಸಂದರ್ಶನ ಸಿದ್ಧತೆ (11 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code | Last Reviewed | Next Revisit |
|---|---|---|---|---|---|---|
| `P08` | `M15.1` | Interview strategy, role positioning, resume & GitHub/LinkedIn | ⬜ Todo | — | — | — |
| `P09` | `M15.2` | Production RAG interview scenarios | ⬜ Todo | — | — | — |
| `P10` | `M15.3` | Agentic AI interview scenarios | ⬜ Todo | — | — | — |
| `P11` | `M15.4` | Fine-tuning & model adaptation interviews | ⬜ Todo | — | — | — |
| `P12` | `M15.5` | LLMOps & production debugging interviews | ⬜ Todo | — | — | — |
| `P13` | `M15.6` | AI system-design interviews: whiteboarding & mock designs | ⬜ Todo | — | — | — |
| `P14` | `M15.7` | Staying current without chasing hype | ⬜ Todo | — | — | — |
| `P15` | `M15.8` | Project & portfolio defense (100x scale / 50% cost-cut) | ⬜ Todo | — | — | — |
| `P16` | `M15.8` | Python coding-round practice *(Optional)* | ⬜ Todo | — | — | — |
| `P17` | `M15.9` | Behavioral communication & mock interview stories | ⬜ Todo | — | — | — |
| `P18` | `M15.10` | Capstone — Full Mock GenAI Interview Loop *(Capstone)* | ⬜ Todo | — | — | — |

</details>

---

## Daily Update Checklist

1. Create or update topic folder under its module (`01-ai-engineering/AI-01-llm-101/A04-pretraining-posttraining/`).
2. Copy `templates/topic-notes.md` (or `templates/project-readme.md` for `P01`–`P07`) so every file starts with a **30-Second Recap** and **Revisit Self-Check**.
3. Update the topic's row in this `README.md` (link, status, `Last Reviewed`, `Next Revisit`) and add/remove it from **Active Revisit Queue**.
4. Commit with topic ID so `git log` stays a searchable timeline:
   ```bash
   git add .
   git commit -m "aie(A04): add pretraining & RLHF notes"
   git push
   ```
