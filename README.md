# AI & Software Engineering Journey

A structured collection of notes, notebooks, code implementations, and projects covering **156 topics across 20 modules** in **AI Engineering**, **Software Engineering**, and **Applied Projects**.

---

## Repository Structure

```text
AIJourney/
├── README.md                        # Curriculum index and topic links
├── 01-ai-engineering/               # AI Engineering modules (A01–A96)
├── 02-software-engineering/         # Software Engineering modules (S01–S42)
├── 03-projects/                     # Portfolio projects & interview prep (P01–P18)
└── templates/                       # Markdown templates for notes and projects
```

---

## Overview

| Track | Modules | Covered | Total |
|---|---:|---:|---:|
| **AI Engineering (`A01`–`A96`)** | 13 | 5 | 96 |
| **Software Engineering (`S01`–`S42`)** | 5 | 4 | 42 |
| **Projects & Interview Prep (`P01`–`P18`)** | 2 | 0 | 18 |
| **Total** | **20** | **9** | **156** |

Status key: `✅ Covered` · `🟨 In Progress` · `⬜ Planned`

---

## 1. AI Engineering (`96` topics, `13` modules)

<details open>
<summary><strong>AI-1 — LLM 101 (9 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A01` | `M1.1` | What an LLM Actually Is | ✅ Covered | [LLM_basics.md](01-ai-engineering/AI-01-llm-101/A01-llm/LLM_basics.md) · [transformer-01.ipynb](01-ai-engineering/AI-01-llm-101/A01-llm/transformer-01.ipynb) · [Transformer-2.ipynb](01-ai-engineering/AI-01-llm-101/A01-llm/Transformer-2.ipynb) |
| `A02` | `M1.2` | Tokenization: tokens, token IDs, cost and latency | ✅ Covered | [tokens.md](01-ai-engineering/AI-01-llm-101/A02-tokenization/tokens.md) · [tokens.ipynb](01-ai-engineering/AI-01-llm-101/A02-tokenization/tokens.ipynb) |
| `A03` | `M1.3` | Inside an LLM: Embeddings, Attention & Transformers | ✅ Covered | [embedding-attention-MoE.md](01-ai-engineering/AI-01-llm-101/A03-embedding-attention-n-MoE/embedding-attention-MoE.md) · [Dense-vs-MoE.png](01-ai-engineering/AI-01-llm-101/A03-embedding-attention-n-MoE/Dense-vs-MoE.png) |
| `A04` | `M1.4` | How LLMs Learn: Pretraining and Post-Training (SFT, RLHF, RLAIF) | ✅ Covered | [How_llms_learn_notes.md](01-ai-engineering/AI-01-llm-101/A04-pretraining-n-posttraining/How_llms_learn_notes.md) |
| `A05` | `M1.5` | How LLM Inference Works: Prefill, Decode, TTFT and KV Caching | ⬜ Planned | — |
| `A06` | `M1.6–M1.7` | Sampling Parameters, Output Limits & Reasoning Models | ⬜ Planned | — |
| `A07` | `M1.8–M1.9` | Context Windows, Capabilities & Failure Modes | ⬜ Planned | — |
| `A08` | `M1.10` | Understanding the Model Landscape (Open vs. Closed & Licensing) | ⬜ Planned | — |
| `A09` | `M1.11–M1.12` | Benchmarks, Leaderboards & Choosing the Right Model | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-2 — Working with LLM APIs (9 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A10` | `M2.1–M2.2` | API Calls, Conversation State & Streaming Responses | ✅ Covered | [working_with_llms.md](01-ai-engineering/AI-02-working-with-llm-apis/A10-working-with-llm-apis/working_with_llms.md) · [work_with_api.ipynb](01-ai-engineering/AI-02-working-with-llm-apis/A10-working-with-llm-apis/work_with_api.ipynb) |
| `A11` | `M2.3` | LangChain Fundamentals & Local Open-Source LLMs (Ollama / Quantization) | ⬜ Planned | — |
| `A12` | `M2.4` | Structured Outputs: Pydantic Schemas, Validation & Repair | ⬜ Planned | — |
| `A13` | `M2.5–M2.6` | Function / Tool Calling, Good Tool Design & Execution Loops | ⬜ Planned | — |
| `A14` | `M2.7` | Multi-Step LLM Workflows: Sequential, Routing & Parallel Execution | ⬜ Planned | — |
| `A15` | `M2.8–M2.9` | Async Concurrency, Batching, Retries, Timeouts & Provider Fallbacks | ⬜ Planned | — |
| `A16` | `M2.10` | Cost, Usage & Observability: Telemetry, Logging & LangSmith | ⬜ Planned | — |
| `A17` | `M2.11` | Comparing Orchestration Frameworks (LangChain, LlamaIndex, LangGraph, DSPy) | ⬜ Planned | — |
| `A18` | `M2.12` | Capstone — Streaming Tool-Using Assistant *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-3 — Prompt Engineering (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A19` | `M3.1–M3.2` | Prompt Anatomy, Zero-Shot & Few-Shot Prompting | ⬜ Planned | — |
| `A20` | `M3.3–M3.5` | Reasoning, System Prompts, Output Control & Behavioral Guardrails | ⬜ Planned | — |
| `A21` | `M3.6–M3.7` | Prompt Reliability, Test Datasets, Versioning, Cost & Caching | ⬜ Planned | — |
| `A22` | `M3.8` | Prompt Injection Basics | ⬜ Planned | — |
| `A23` | `M3.7` | DSPy and Automatic Prompt Optimization *(Optional)* | ⬜ Planned | — |
| `A24` | `M3.9` | Capstone — Optimize a Real Prompt *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-4 — RAG (13 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A25` | `M4.1` | Data Ingestion & Complex Document Parsing (PDF, OCR, Unstructured, Docling) | ⬜ Planned | — |
| `A26` | `M4.2` | Chunking Strategies: Fixed, Recursive, Structural & Semantic | ⬜ Planned | — |
| `A27` | `M4.3–M4.4` | Embeddings Fundamentals, Model Selection & Similarity Search | ⬜ Planned | — |
| `A28` | `M4.5` | Vector Databases & ANN Search (pgvector / Qdrant) | ⬜ Planned | — |
| `A29` | `M4.6` | Sparse & Hybrid Retrieval: BM25 and Reciprocal Rank Fusion | ⬜ Planned | — |
| `A30` | `M4.7` | Capstone — Build a Hybrid Search Engine *(Capstone)* | ⬜ Planned | — |
| `A31` | `M4.8` | RAG Architecture & When to Use It | ⬜ Planned | — |
| `A32` | `M4.9` | Baseline RAG from Scratch & Context Assembly | ⬜ Planned | — |
| `A33` | `M4.10–M4.11` | Reranking (Cross-Encoders), Query Transformation & RAG-Fusion | ⬜ Planned | — |
| `A34` | `M4.12` | Grounding, Citations & Abstention | ⬜ Planned | — |
| `A35` | `M4.13` | Advanced RAG Variants (CRAG, Self-RAG, Multi-Hop) & Text-to-SQL | ⬜ Planned | — |
| `A36` | `M4.13–M4.14` | RAG Frameworks (LlamaIndex / LangChain) & Graph RAG Concepts | ⬜ Planned | — |
| `A37` | `M4.15` | Capstone — Deploy an Advanced RAG Application *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-5 — LLM Evaluations (7 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A38` | `M7.1–M7.2` | LLM Evaluations Intro, Paradigms & Golden Datasets | ⬜ Planned | — |
| `A39` | `M7.2` | LLM-as-a-Judge & Judge Reliability | ⬜ Planned | — |
| `A40` | `M7.3` | Offline vs. Online Evaluations | ⬜ Planned | — |
| `A41` | `M7.4–M7.5` | Model Benchmarks, Leaderboards & Benchmark Evolution (MMLU to HLE) | ⬜ Planned | — |
| `A42` | `M7.6` | Custom Model Evaluations (Like-for-Like Task Evals) | ⬜ Planned | — |
| `A43` | `M7.8` | RAG Evals: Recall@K, Faithfulness, RAGAS & DeepEval | ⬜ Planned | — |
| `A44` | `M7.7` | Building an Eval Suite & CI/CD Regression Testing | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-6 — AI Security (5 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A45` | `M8.1–M8.2` | AI Threat Model, Prompt Injection & Data Exfiltration | ⬜ Planned | — |
| `A46` | `M8.3` | Jailbreaks, Guardrails & Moderation | ⬜ Planned | — |
| `A47` | `M8.5–M8.6` | RAG Security, Access Control, Data Privacy, PII & Secrets Hygiene | ⬜ Planned | — |
| `A48` | `M8.7–M8.8` | Red Teaming AI Systems & Responsible AI Governance (EU AI Act / India DPDP) | ⬜ Planned | — |
| `A49` | `M8.9` | Capstone — Red-Team & Secure an Agentic RAG App *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-7 — AI Agents (8 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A50` | `M5.1–M5.2` | Agent Fundamentals, ReAct Loop, Planning & Reflection | ⬜ Planned | — |
| `A51` | `M5.3` | Tools for Agents & Connecting RAG as a Tool | ⬜ Planned | — |
| `A52` | `M5.4` | MCP (Model Context Protocol): Servers, Clients, Testing & Auth | ⬜ Planned | — |
| `A53` | `M5.7` | Building Agents with LangGraph: State, Nodes, Edges & Cycles | ⬜ Planned | — |
| `A54` | `M5.7` | LangGraph Checkpointing, Persistence & Human-in-the-Loop | ⬜ Planned | — |
| `A55` | `M5.6` | Multi-Agent Architectures & A2A vs. MCP | ⬜ Planned | — |
| `A56` | `M5.9–M5.10` | Agent Reliability, UX, Failure Recovery & Framework Comparison | ⬜ Planned | — |
| `A57` | `M5.11` | Capstone — Build a Production-Style Agent *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-8 — Context Engineering and Memory (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A58` | `M6.1–M6.2` | Context Budgets, Selection & Assembly | ⬜ Planned | — |
| `A59` | `M6.3 & M6.5` | Compression, Compaction & Long-Context Strategies | ⬜ Planned | — |
| `A60` | `M5.5 & M6.4` | Agent Memory Basics, State & External Offloading | ⬜ Planned | — |
| `A61` | `M6.6–M6.7` | Tool Context Management & Prefix Caching Efficiency | ⬜ Planned | — |
| `A62` | `M6.8` | Harness Engineering (Loops, Permissions & Durable Artifacts) | ⬜ Planned | — |
| `A63` | `M6.9` | Capstone — Context-Managed Long-Horizon Agent *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-9 — Agent Evaluation and Security (2 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A64` | `M7.9` | Agent Evals: Trajectories, Tool Accuracy & Failure Recovery | ⬜ Planned | — |
| `A65` | `M5.8 & M8.4` | Agent & Tool Security: Sandboxing, Approval Gates & MCP Red-Teaming | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-10 — LLMOps and AI System Design (12 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A66` | `M9.1–M9.2` | AI System Design Framework & Context/Knowledge Architecture | ⬜ Planned | — |
| `A67` | `M9.3–M9.5` | Model Routing, Latency Optimization & Caching Architecture | ⬜ Planned | — |
| `A68` | `M9.6–M9.8` | Reliability, Pipeline Orchestration, Monitoring & Feedback Loops | ⬜ Planned | — |
| `A69` | `M9.9–M9.10` | Capstone — AI System Design Case Studies & Architecture Doc *(Capstone)* | ⬜ Planned | — |
| `A70` | `M10.1–M10.2` | What LLMOps Adds & Preparing Apps for Production | ⬜ Planned | — |
| `A71` | `M10.3` | Experiment Tracking & Prompt Versioning (MLflow & Langfuse) | ⬜ Planned | — |
| `A72` | `M10.4–M10.5` | CI Evaluation Release Gates (DeepEval) & Runtime Guardrails | ⬜ Planned | — |
| `A73` | `M10.6` | Application Serving & Containerization (FastAPI SSE, UI, Docker Compose) | ⬜ Planned | — |
| `A74` | `M10.8` | Deployment on AWS: EC2, IAM, Secrets Manager, CodeDeploy & ALB | ⬜ Planned | — |
| `A75` | `M10.9–M10.10` | Monitoring (Prometheus/Grafana/Langfuse), Incidents & Rollbacks | ⬜ Planned | — |
| `A76` | `M10.11` | Capstone — LLMOps Project *(Capstone)* | ⬜ Planned | — |
| `A77` | `M11.6` | Self-Hosting Open Models: vLLM, Quantization & GPU Sizing *(Optional)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-11 — Managed AI Platforms (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A78` | `M11.1–M11.2` | Model Consumption Modes & Cloud Platforms (Bedrock, Vertex, Azure) | ⬜ Planned | — |
| `A79` | `M11.3–M11.4` | Identity, Networking, Tenancy, Regions & India Compliance | ⬜ Planned | — |
| `A80` | `M11.5–M11.6` | Capacity, Quotas, Cost & Open-Weight Platforms (HF, Together, Modal) | ⬜ Planned | — |
| `A81` | `M11.7` | Model Routers & LLM Gateways (OpenRouter, Portkey, LiteLLM) | ⬜ Planned | — |
| `A82` | `M11.8–M11.9` | Managed Building Blocks (Build vs. Buy), Portability & Migration | ⬜ Planned | — |
| `A83` | `M11.10` | Capstone — Deploy on a Managed Platform *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-12 — Multimodal 101: Beyond Text (7 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A84` | `M12.1–M12.3` | Multimodal Foundations, Vision Tokens, Capabilities & Failure Modes | ⬜ Planned | — |
| `A85` | `M12.4` | Vision: Documents, Charts & Visual RAG | ⬜ Planned | — |
| `A86` | `M12.5 & M12.9` | Image/Video Generation & Video Understanding *(Optional)* | ⬜ Planned | — |
| `A87` | `M12.6–M12.8` | Audio Tokens, STT/TTS (Whisper) & Real-Time Voice Interactions | ⬜ Planned | — |
| `A88` | `M12.10` | Multimodal Embeddings & Cross-Modal Search (CLIP / SigLIP) | ⬜ Planned | — |
| `A89` | `M12.11–M12.12` | Evaluating Multimodal Systems, Cost, Latency & Architecture | ⬜ Planned | — |
| `A90` | `M12.13` | Capstone — Ship a Multimodal Build *(Capstone)* | ⬜ Planned | — |

</details>

<details>
<summary><strong>AI-13 — Fine-Tuning (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `A91` | `M13.1–M13.2` | Should You Fine-Tune? & Data Curation for Fine-Tuning | ⬜ Planned | — |
| `A92` | `M13.3–M13.4` | Supervised Fine-Tuning (TRL), LoRA & QLoRA (PEFT, Unsloth, Axolotl) | ⬜ Planned | — |
| `A93` | `M13.5–M13.7` | Preference Tuning (DPO), Reinforcement Fine-Tuning (RFT) & Distillation *(Optional)* | ⬜ Planned | — |
| `A94` | `M13.8` | Evaluating Fine-Tunes Against Prompted Baselines | ⬜ Planned | — |
| `A95` | `M13.9` | Serving the Adapter: Merging, Multi-LoRA vLLM & Ollama Export *(Optional)* | ⬜ Planned | — |
| `A96` | `M13.10` | Capstone — A LoRA That Beats a Prompted Baseline *(Capstone)* | ⬜ Planned | — |

</details>

---

## 2. Software Engineering (`42` topics, `5` modules)

<details open>
<summary><strong>SWE-1 — Engineering Practices (6 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `S01` | `M0.5` | Git workflow, branching and pull requests | ✅ Covered | [git_notes.md](02-software-engineering/SWE-01-engineering-practices/S01-git-workflow/git_notes.md) |
| `S02` | `M0.1` | Project structure, dependency management and configuration | ✅ Covered | [S02-Python-Project-Structure-Dependency-Managem.md](02-software-engineering/SWE-01-engineering-practices/S02-project_structure_dependency_management_and_configuration/S02-Python-Project-Structure-Dependency-Managem.md) · [hands_on.ipynb](02-software-engineering/SWE-01-engineering-practices/S02-project_structure_dependency_management_and_configuration/hands_on.ipynb) |
| `S03` | `M0.1` | Testing with pytest: unit tests, fixtures and mocking | ✅ Covered | [s03_testing_with_pytest_notes.md](02-software-engineering/SWE-01-engineering-practices/S03-Testing_using_pytest/s03_testing_with_pytest_notes.md) · [handson/](02-software-engineering/SWE-01-engineering-practices/S03-Testing_using_pytest/handson/) |
| `S04` | `M0.1` | Type hints, linting, formatting and pre-commit hooks | ⬜ Planned | — |
| `S05` | `M0.1` | Async Python and concurrency in practice | ✅ Covered | [s05_async_python_concurrency.md](02-software-engineering/SWE-01-engineering-practices/S05-Async_python/s05_async_python_concurrency.md) · [async.ipynb](02-software-engineering/SWE-01-engineering-practices/S05-Async_python/async.ipynb) |
| `S06` | `M0.6` | AI-Assisted Software Development | ⬜ Planned | — |

</details>

<details>
<summary><strong>SWE-2 — Backend Depth (10 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `S07` | `M0.2` | API design: REST conventions, idempotency, pagination and error formats | ⬜ Planned | — |
| `S08` | `M0.3` | Building APIs with FastAPI: routes, validation, DI, logging and error handling | ⬜ Planned | — |
| `S09` | `M0.3` | Profiling basics and performance thinking | ⬜ Planned | — |
| `S10` | `M0.4` | Data & persistence basics: SQL and PostgreSQL | ⬜ Planned | — |
| `S11` | `M0.4` | Migrations and async SQLAlchemy | ⬜ Planned | — |
| `S12` | `M0.2` | Authentication and authorization: JWT, sessions and roles | ⬜ Planned | — |
| `S13` | `M0.4` | Background jobs and task queues | ⬜ Planned | — |
| `S14` | `M0.4` | Redis: caching and rate limiting | ⬜ Planned | — |
| `S15` | `M0.3` | Streaming with SSE and WebSockets, and file uploads | ⬜ Planned | — |
| `S16` | `M0.3` | API security basics: OWASP top risks | ⬜ Planned | — |

</details>

<details>
<summary><strong>SWE-3 — Design Principles (4 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `S17` | `M0.3` | SOLID and dependency injection | ⬜ Planned | — |
| `S18` | `M0.3` | Backend patterns: repository, strategy and adapter | ⬜ Planned | — |
| `S19` | `M0.3` | Layered architecture and clean boundaries | ⬜ Planned | — |
| `S20` | `M0.3` | Design docs and architecture decision records | ⬜ Planned | — |

</details>

<details>
<summary><strong>SWE-4 — System Design (10 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `S21` | `M9.1` | Requirements and capacity estimation: QPS, storage and token cost | ⬜ Planned | — |
| `S22` | `M9.4` | Stateless services and load balancing | ⬜ Planned | — |
| `S23` | `M9.2` | Databases: choosing, replication and sharding concepts | ⬜ Planned | — |
| `S24` | `M9.5` | Caching layers and CDNs | ⬜ Planned | — |
| `S25` | `M9.7` | Queues and event-driven design | ⬜ Planned | — |
| `S26` | `M9.6` | Reliability: timeouts, retries and circuit breakers | ⬜ Planned | — |
| `S27` | `M9.6` | Consistency, CAP and trade-offs | ⬜ Planned | — |
| `S28` | `M9.8` | Observability: logs, metrics, traces and SLOs | ⬜ Planned | — |
| `S29` | `M9.9` | Case study: design a RAG service | ⬜ Planned | — |
| `S30` | `M9.9` | Case study: design an agent platform | ⬜ Planned | — |

</details>

<details>
<summary><strong>SWE-5 — Deployment and Operations (12 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `S31` | `M0.7` | Linux, networking, DNS, TLS and reverse proxies | ⬜ Planned | — |
| `S32` | `M0.7` | Containers & deployment: Docker images, multi-stage builds and compose | ⬜ Planned | — |
| `S33` | `M0.7` | Deploy to a VM end to end with public URL and secrets | ⬜ Planned | — |
| `S34` | `M0.7` | Deploy to a managed container platform | ⬜ Planned | — |
| `S35` | `M0.8` | Capstone — Ship a No-AI REST Service *(Capstone)* | ⬜ Planned | — |
| `S36` | `M10.7` | CI with GitHub Actions | ⬜ Planned | — |
| `S37` | `M10.7` | CD, environments and secrets | ⬜ Planned | — |
| `S38` | `M10.8` | Production database: backups and restore drills | ⬜ Planned | — |
| `S39` | `M10.8` | Safe releases: canary deployments and rollback | ⬜ Planned | — |
| `S40` | `M10.9` | Monitoring, alerting and runbooks | ⬜ Planned | — |
| `S41` | `M10.10` | Incident handling and postmortems | ⬜ Planned | — |
| `S42` | `M10.8` | Cost control, infrastructure as code intro and Kubernetes concepts *(Optional)* | ⬜ Planned | — |

</details>

---

## 3. Projects & Interview Prep (`18` topics, `2` modules)

<details open>
<summary><strong>PRJ-1 — Portfolio Projects (7 topics)</strong></summary>

| ID | Ref | Project | Status | Repo / Docs |
|---|---|---|---|---|
| `P01` | `P14.1` | Document Q&A platform (Level 4 RAG + FastAPI + evals) | ⬜ Planned | — |
| `P02` | `P14.2` | Resume <-> JD screening agent | ⬜ Planned | — |
| `P03` | `P14.3` | Multi-agent research report system (LangGraph) | ⬜ Planned | — |
| `P04` | `P14.4` | MCP server for a real tool | ⬜ Planned | — |
| `P05` | `P14.5` | Monitored production API (LLMOps + Auth + DB + CI) | ⬜ Planned | — |
| `P06` | `P14.6` | Voice or multimodal build | ⬜ Planned | — |
| `P07` | `P14.7` | Portfolio & positioning: case studies, repos & demos | ⬜ Planned | — |

</details>

<details>
<summary><strong>PRJ-2 — Interview Preparation (11 topics)</strong></summary>

| ID | Ref | Topic | Status | Notes & Code |
|---|---|---|---|---|
| `P08` | `M15.1` | Interview strategy, role positioning, resume & GitHub/LinkedIn | ⬜ Planned | — |
| `P09` | `M15.2` | Production RAG interview scenarios | ⬜ Planned | — |
| `P10` | `M15.3` | Agentic AI interview scenarios | ⬜ Planned | — |
| `P11` | `M15.4` | Fine-tuning & model adaptation interviews | ⬜ Planned | — |
| `P12` | `M15.5` | LLMOps & production debugging interviews | ⬜ Planned | — |
| `P13` | `M15.6` | AI system-design interviews: whiteboarding & mock designs | ⬜ Planned | — |
| `P14` | `M15.7` | Staying current without chasing hype | ⬜ Planned | — |
| `P15` | `M15.8` | Project & portfolio defense (100x scale / 50% cost-cut) | ⬜ Planned | — |
| `P16` | `M15.8` | Python coding-round practice *(Optional)* | ⬜ Planned | — |
| `P17` | `M15.9` | Behavioral communication & mock interview stories | ⬜ Planned | — |
| `P18` | `M15.10` | Capstone — Full Mock GenAI Interview Loop *(Capstone)* | ⬜ Planned | — |

</details>
