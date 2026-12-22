# A03 (M1.3) — Inside an LLM: Embeddings, Attention & Transformers

**Track / Module:** AI · LLM 101 (L1)  
**Topics Covered:** Token Embeddings, Parameter Counts (8B to 400B+), Q/K/V & Causal Multi-Head Attention Intuition, Dense vs. Mixture-of-Experts (MoE) Architectures.

---

## 1. Token Embeddings (Static vs. Contextual)

* **What are Token Embeddings?**
  * Models cannot process raw text; tokenizers convert text into integer Token IDs.
  * Token IDs carry no semantic meaning on their own. An embedding layer (`nn.Embedding(vocab_size, d_model)`) maps each Token ID to a dense vector of numbers.
  * After training, tokens with similar meanings sit close to each other in this vector space (high cosine similarity).
* **Static vs. Contextual Embeddings:**
  * **Static Embeddings:** The output of `nn.Embedding` is static—a word like *"Apple"* (fruit vs. company) gets the exact same initial vector regardless of where it appears.
  * **Positional Information:** Positional Encoding (e.g., sinusoidal or RoPE) is added so the model understands token order.
  * **Contextual Embeddings:** As token vectors pass through **Self-Attention** layers, they gather information from surrounding tokens. The resulting vector carries semantic meaning + positional info + surrounding context.
* **Engineering Trade-off:**
  * Embedding table parameters = $\text{vocab\_size} \times d_{\text{model}}$.
  * A larger vocabulary reduces sequence length (fewer tokens per sentence, faster generation) but increases VRAM usage in the embedding and LM head layers.

---

## 2. Parameter Counts (8B to 400B+) & AI Engineering Significance

* **Parameters = Capacity (Not Absolute Intelligence):**
  * More parameters generally increase world knowledge and improve performance on complex tasks: coding, multi-step reasoning, math, long-context retention, and agentic workflows (stronger zero-shot performance).
  * **Caveat:** Size $\neq$ Intelligence. Data quality and post-training matter heavily—a well-trained smaller model (e.g., 14B) can rival older larger models (e.g., 70B).
* **Where Do Parameters Live in a Transformer?**
  * Roughly **2/3 of the parameters** in a Transformer block live inside the **FeedForward Network (FFN)**, and ~1/3 in Attention ($W_Q, W_K, W_V, W_O$).
  * Scaling $d_{\text{model}}$ by $2\times$ scales block parameters by $4\times$ (quadratic growth).
* **VRAM & Hardware Rule of Thumb:**
  * Weights are stored on Disk (SSD) and loaded into **GPU VRAM** when the server starts.
  * **FP16 / BF16:** ~2 bytes per parameter (e.g., 8B model $\approx 16\text{ GB}$ VRAM; 70B $\approx 140\text{ GB}$; 405B $\approx 810\text{ GB}$), plus extra VRAM for **KV-Cache**.
  * **4-bit Quantization:** ~0.5 bytes per parameter (reduces memory by ~4x).
* **Latency & Memory Bandwidth Bottleneck:**
  * During autoregressive decoding, generating *every single token* requires the GPU to read all active model weights from VRAM.
  * Larger models have higher Time Per Output Token (TPOT) and lower tokens/sec.
* **Multi-GPU Serving & Inference Engineering:**
  * **Model Replication:** If a model fits on one GPU (e.g., 8B), full copies are loaded onto multiple GPUs to serve more users concurrently.
  * **Sharding / Parallelism:** If a model exceeds one GPU's VRAM (e.g., 70B, 405B), a single copy is split across GPUs using **Tensor Parallelism** (splitting weight matrices across GPUs connected via NVLink) or **Pipeline Parallelism** (splitting layers across GPUs).
  * **Inference Optimizations:** Production engines (like vLLM) maximize GPU utilization using **Continuous Batching** (serving many users in parallel in a single forward pass) and **PagedAttention** (efficient KV-cache memory management).
* **Production System Design (Model Routing):**
  * Bigger is not always better. Route simple tasks (classification, JSON extraction, basic RAG) to **8B models** for low latency and cost; reserve **70B–400B+ models** for complex reasoning, coding, or acting as a quality judge.

---

## 3. Queries, Keys, Values (Q/K/V) & Causal Multi-Head Attention

* **Q, K, V Intuition:**
  * **Query ($Q$):** *"What information am I looking for?"*
  * **Key ($K$):** *"What information do I have?"* (acts like a label/index).
  * **Value ($V$):** *"What is my actual content?"* (the information shared when $Q$ matches $K$).
* **Causal Attention (Next-Token Prediction):**
  * LLMs are trained on the next-token prediction objective.
  * An upper-triangular causal mask (`torch.triu(..., diagonal=1)`) sets attention scores for future tokens to $-\infty$.
  * After Softmax ($e^{-\infty} = 0$), each token can strictly attend only to itself and previous tokens—preventing data leakage from the future.
* **Multi-Head Attention Intuition:**
  * Instead of one attention view, the $d_{\text{model}}$ vector is split across $H$ heads, each with $\text{head\_dim} = d_{\text{model}} / H$ (using `view` and `transpose`).
  * Splitting into more heads does **not** increase the total parameter count of $W_Q, W_K, W_V, W_O$.
  * Each head independently computes attention weights to capture different relationships (e.g., subject-verb agreement, local context, sentiment).
  * Outputs from all heads are concatenated back to $d_{\text{model}}$ and passed through $W_O$ (`nn.Linear(d_model, d_model)`) to mix information across heads.
* **PyTorch `nn.Linear(in_features, out_features)` Note:**
  * `out_features` determines the **number of neurons** in the layer; every neuron receives all `in_features`.

---

## 4. Dense vs. Mixture-of-Experts (MoE) Architectures

* **Dense Architecture (e.g., Llama-3 8B / 70B / 405B):**
  * Uses a single large FFN per Transformer block.
  * **100% of parameters** are activated for every single token $\rightarrow$ high compute cost and slower inference at large scales.
* **Mixture-of-Experts (MoE) Architecture (e.g., Mixtral 8x7B, DeepSeek-V3):**
  * Replaces the single giant FFN in each layer with multiple smaller FFNs (**Experts**) + a lightweight **Router** (`nn.Linear(d_model, num_experts)`).
  * For every token at every layer, the Router selects only the **Top-$K$ experts** (e.g., Top-2 out of 8).
* **How Dimensions Are Managed:**
  * Unlike Multi-Head Attention (which concatenates), MoE computes a **Weighted Sum** of the selected experts' outputs:
    $$\text{Output} = \sum_{i \in \text{Top-}K} w_i \cdot \text{Expert}_i(x)$$
  * Because every expert maps $d_{\text{model}} \rightarrow d_{\text{ff}} \rightarrow d_{\text{model}}$, the final output dimension remains $d_{\text{model}}$.
* **MoE vs. Fine-Tuning Adapters (LoRA):**
  * MoE is built into the core architecture from **pre-training** and replaces the FFN with per-token dynamic routing.
  * LoRA adapters are **post-training add-ons** attached to frozen weights, typically selected per task rather than per token.
* **Total Parameters vs. Active Parameters:**
  * **Total Parameters** (e.g., 47B in Mixtral 8x7B, 671B in DeepSeek-V3) determine **Knowledge Capacity** and **VRAM Requirements**.
  * **Active Parameters** (e.g., 13B in Mixtral 8x7B, 37B in DeepSeek-V3) determine **Compute Cost and Inference Speed (Latency)**.
  * *Why MoE is cheaper:* Compared to a **same-capacity Dense model**, MoE achieves similar intelligence while running only a fraction of the neurons per token.
  * *Critical VRAM Trade-off:* Even though only a few experts are active per token, **all experts must be loaded into VRAM** because the router can pick any expert for the next token.
* **Router Design & Routing Collapse:**
  * **Why a simple Linear Router?** Non-linearity is already introduced by `Top-K` selection + `Softmax`, and the input $x$ is already non-linear after Attention.
  * **Routing Collapse:** A "rich-get-richer" failure mode where the router sends almost all tokens to 1–2 experts, leaving other experts untrained (dead experts). Adding a heavy MLP router increases latency and worsens collapse without improving quality.
  * **Mitigations:** Auxiliary **Load-Balancing Loss**, **Shared Experts** (always-on experts for common patterns), and **Dynamic Bias** (as used in DeepSeek-V3).

---

## 5. Quick Engineering Sanity Checks

1. **Can a 47B Total / 13B Active MoE model run on a single 48 GB GPU in FP16?**
   * **No.** In FP16 (~2 bytes/param), all 47B parameters must fit in VRAM ($\approx 94\text{ GB}$). You need multi-GPU parallelism or quantization (e.g., 4-bit $\approx 24\text{–}28\text{ GB}$).
2. **Why choose an 8B model over a 400B model for JSON extraction / classification?**
   * An 8B model fits on a single affordable GPU (~16 GB VRAM in FP16) with low latency and cost. Using a 400B model adds unnecessary multi-GPU overhead, latency, and cost for a simple task.