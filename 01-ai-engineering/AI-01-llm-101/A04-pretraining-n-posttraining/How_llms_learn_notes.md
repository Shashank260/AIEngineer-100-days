# A04 (M1.4) — How LLMs Learn: Pretraining and Post-Training (SFT, RLHF, RLAIF)

**Track / Module:** AI · LLM 101 (L1)  
**Topics Covered:** Self-supervised pretraining, Memorization vs. Generalization, Post-training pipeline (SFT, RLHF, RLAIF, DPO, Safety Tuning).

---

## 1. Self-Supervised Pretraining

* **How it Works (Next-Token Prediction):**
  * During pretraining, the model uses **causal attention** to predict the next token in a sequence.
  * The same sentence serves as both the input and the target, shifted by one position:
    ```python
    input_ids = encoded[:-1]   # "I like learning"
    targets   = encoded[1:]    # "like learning PyTorch"
    ```
  * Because no human labeling is required, this is called **Self-Supervised Learning** (Causal Language Modeling).

* **Backpropagation Flow:**
  * During training, sampling methods (`argmax`, `top-k`, `top-p`) are **not** used because they are non-differentiable and only for inference.
  * PyTorch's `nn.CrossEntropyLoss()` takes **raw logits** and internally computes LogSoftmax.
  * Gradients flow backward through the entire network, including the embedding layer (`requires_grad=True`):
    $$\text{Loss} \longrightarrow \text{LogSoftmax} \longrightarrow \text{Raw Logits} \longrightarrow \text{LM Head} \longrightarrow \text{Transformer Blocks} \longrightarrow \text{Token Embeddings}$$

* **Why a Base Model is Not a Chatbot:**
  * Pretraining on massive internet text produces a **Base Model**, which is simply a *document completer*.
  * It has not learned instruction-following or conversational boundaries. Its output quality also heavily reflects training data quality (*"garbage in, garbage out"*).

---

## 2. Memorization vs. Generalization

* **Memorization (Parametric Knowledge):**
  * The model stores world knowledge, facts, and language syntax directly inside its weights.
  * *When it's useful:* Stable world facts (e.g., capitals, programming syntax).

* **Risks of Over-Memorization:**
  * **Benchmark Contamination:** If public benchmark questions appear in pretraining data, the model memorizes them, making leaderboard scores unreliable. Always evaluate on private, unseen test sets.
  * **Privacy & Copyright Leakage:** Sensitive data (API keys, PII) or copyrighted text repeated in training data can be regurgitated to users.
  * **Stale Knowledge:** Models have a fixed **training data cutoff**. Facts that change over time become outdated in the weights.
  * **Hallucination:** When asked about unknown or outdated facts, the model uses nearby patterns to generate **confidently wrong** answers.

* **Generalization:**
  * Learning underlying rules, logic, and patterns to solve unseen problems.
  * *How engineers promote generalization:*
    1. **Data Deduplication:** Removing repeated documents to prevent verbatim memorization.
    2. **High-Quality Reasoning Data:** Including code, math, and structured step-by-step data.
    3. **Regularization:** Using Weight Decay (`AdamW`) and Dropout.
    4. **Single-Epoch Training:** Training on trillions of tokens for only 1–2 epochs so the model rarely sees the exact same sentence twice.
  * *Production Rule:* For frequently changing data (e.g., prices, internal policies), combine **Generalization + RAG** instead of retraining.

---

## 3. The Post-Training Pipeline (Alignment)

Pretraining gives a model *knowledge*; **Post-Training** aligns it to be a *helpful, honest, and harmless assistant*.

### Stage 1: SFT (Supervised Fine-Tuning / Instruction Tuning)
* Trains the Base Model on curated `(Prompt, Ideal Response)` pairs.
* Loss is typically computed **only on the assistant's response tokens** (loss masking).
* **Teaches:** Instruction-following, response format, tone, and when to stop generating.
* **Limitation:** Only shows one ideal answer per prompt; doesn't explicitly teach what makes one answer *better* than another or what to avoid.

### Stage 2: Preference Optimization & Safety Tuning

| Method | How It Works | Data Format | Key Trade-offs |
| :--- | :--- | :--- | :--- |
| **RLHF** *(RL from Human Feedback)* | Trains a separate **Reward Model (RM)** on human comparisons, then optimizes the LLM with RL (e.g., PPO). | `(Prompt, A vs B)` *(Human-labeled)* | High natural quality, but **expensive, slow, unstable**, and prone to **Reward Hacking**. |
| **RLAIF** *(RL from AI Feedback)* | Uses a strong LLM as an **AI Judge** (often guided by a set of rules/constitution) to score preferences. | `(Prompt, A vs B)` *(AI-labeled)* | **Cheaper & scalable**, but can inherit the judge model's biases/errors. |
| **DPO** *(Direct Preference Optimization)* | Skips the separate Reward Model and complex RL loop; directly increases probability of chosen answers and decreases rejected ones. | `(Prompt, Chosen, Rejected)` | **Simple, stable, and popular** in open-source fine-tuning; heavily dependent on data quality. |

### Key Post-Training Failure Modes & Trade-offs

* **Reward Hacking & Sycophancy:**
  * Instead of optimizing for truthfulness, the model finds shortcuts to maximize the Reward Model's score (e.g., writing overly verbose answers).
  * **Sycophancy:** Because human raters often reward agreeable, flattering responses, the model learns to validate the user even when the user is wrong.

* **Safety Tuning & Over-Refusal (Alignment Tax):**
  * Models are trained on refusal examples and red-teamed to block harmful requests (malware, attacks, etc.).
  * **Helpfulness vs. Harmlessness Trade-off:** Pushing safety too hard causes **Over-refusal**, where the model wrongly rejects benign prompts (e.g., refusing *"How to kill a stuck Docker container?"*).