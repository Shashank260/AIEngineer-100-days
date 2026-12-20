# A02 (M1.2) — Tokenization: Tokens, Token IDs, Cost & Latency

LLMs cannot read raw text, letters, or words—they only process **numbers**. Tokenization is the first step that converts text into integer **Token IDs** (and decodes predicted IDs back into text).

---

## 1. Characters vs. Words vs. Tokens (and Token IDs)

| Approach | How it works | Problem / Tradeoff |
|---|---|---|
| **Characters** | Splits every letter (`c`, `a`, `t`) | Tiny vocabulary, but sequences become very long, making it hard for the model to track context. |
| **Words** | Each word is one unit (`cat`, `playing`) | Huge vocabulary; any new word, slang, or typo becomes an Unknown Token (`<UNK>`). |
| **Tokens (Subwords)** | Common words stay whole (`apple`); rare/long words split (`un` + `believ` + `able`) | **Best balance** between vocabulary size and sequence length. |

* **Token IDs:** Every unique token in the tokenizer's dictionary is assigned a fixed integer ID (e.g., `"Hello world"` → `["Hello", " world"]` → `[9906, 1917]`).
* **Vocabulary Size:** Total number of unique tokens the model knows (e.g., ~100k in GPT-4, ~200k in GPT-4o).

---

## 2. How Byte-Pair Encoding (BPE) Works

* **Byte-Level Base Vocabulary (`0–255`):** Modern tokenizers (GPT-4, Llama) start with raw UTF-8 bytes (`1 byte = 8 bits` → `2^8 = 256` possible values from `0` to `255`). Because any text, language, or emoji can be represented as bytes, there are **zero `<UNK>` errors**.
* **Pre-tokenization (Regex Split):** Before merging, text is split into chunks (words, spaces, punctuation). Merges are restricted within chunks so unrelated items (like `"dog"` and `"."`) don't merge into messy tokens.
* **Iterative Merging (Training):**
  1. Convert the training corpus into UTF-8 bytes (`0–255`).
  2. Count the frequency of all adjacent token pairs.
  3. Merge the most frequent pair into a new token with the next sequential ID (`256`, `257`, `258`, ...). Original IDs are **never deleted**, so IDs remain serial (`0` to `vocab_size - 1`) with no gaps.
  4. Repeat until `vocab_size` is reached.
* **Vocab Size Tradeoff:** Making the vocabulary too large bloats the **Embedding Layer** and final **Softmax (LM Head)** matrix (`vocab_size × d_model`), increasing GPU memory usage and slowing down prediction.
* **Inference:** The trained tokenizer saves the **Merge Rules** (in the exact order learned) and the **Vocab Table**. New text is converted to UTF-8 bytes, and saved merge rules are applied in order to produce Token IDs.

---

## 3. Cross-Language, Code, Numbers & The Tokenization Tax

### Cross-Language: The Tokenization Tax (UTF-8 + Data Shortage)
Non-English languages like Kannada pay a **"Tokenization Tax"**—requiring **3x–5x more tokens** than English for the same meaning:
* **UTF-8 Byte Overhead:**
  * English ASCII characters take **1 byte** (`'a'` → `[97]`).
  * Kannada characters take **3 bytes** (`'ಕ'` → `[224, 178, 149]`); emojis take **4 bytes**.
  * Worst-case (no merges): 1 English char = 1 token, while **1 Kannada char = 3 tokens**.
* **Training Data Shortage:** Because internet data is heavily English-dominated, English words claim most of the fixed BPE vocabulary slots. For Kannada, early merge steps are spent just combining raw UTF-8 bytes into single characters, leaving few slots for full words.

### Code & Number Tokenization
* **Code:** Indentation (4 spaces), symbols, and long `snake_case` names can burn many tokens. Modern tokenizers (e.g., `o200k_base`) merge multiple spaces into a single token to improve code efficiency.
* **Numbers:** BPE treats numbers as plain text, splitting digits inconsistently (e.g., `3847` → `["384", "7"]`, `9182` → `["91", "82"]`).

### Context Limits, KV Cache & Token Count
Even with **KV Cache** (which caches past Key/Value vectors to avoid recomputation), context limits exist due to:
1. **GPU VRAM Limits:** Storing K and V vectors for every token across all layers eventually runs out of memory.
2. **Positional Encoding Limits:** Models struggle or fail beyond their trained sequence length.
3. **Attention Overhead:** Every new token's Query still attends to all previous cached Keys.

* **Impact of Token Count:** A `4,000`-token context window fits ~8 pages of English (~500 tokens/page), but only ~2 pages of Kannada (~2,000 tokens/page), while consuming more KV Cache memory and requiring more generation loop iterations.

---

## 4. Example: Tokenization & Decoder Working

Encoding **`"Hello ಕ"`** (assuming `"Hello"` = `9906`, `" "` = `32`, and for `'ಕ'` `[224, 178, 149]`, BPE only merged `(224, 178)` into `256`):

1. **Encoding (Text → Token IDs):**
   * UTF-8 bytes: `"Hello"` → `[72, 101, 108, 108, 111]`, `" "` → `[32]`, `'ಕ'` → `[224, 178, 149]`
   * Apply BPE merges → Final input to LLM: `[9906, 32, 256, 149]`
2. **Model Prediction:** The LLM only sees integers (`0` to `vocab_size - 1`) and learns sequence patterns (e.g., `256` is followed by `149`).
3. **Decoding (Token IDs → Text):**
   * **Vocab Lookup:** Maps IDs back to raw bytes (`256` → `[224, 178]`, `149` → `[149]`).
   * **UTF-8 Reconstruction:** The UTF-8 decoder reads the leading bits of `224` (`11100000`), recognizes a **3-byte character**, combines `[224, 178, 149]` (24 bits), and outputs **`ಕ`**.
   * **Streaming Buffer:** During token-by-token streaming, the decoder buffers incomplete byte sequences (like `[224, 178]`) until the remaining byte (`149`) arrives, preventing broken symbols on screen.

---

## 5. Cost & Latency

### How Tokens Drive Cost
* **Pricing:** Charged **per 1 Million tokens**.
* **Output Costs 3x–5x More Than Input:**
  * **Input (Prefill):** Processed in **parallel** on the GPU (fast).
  * **Output (Decode):** Generated **1 token at a time** (autoregressive), loading model weights from GPU memory every step (slower, GPU-heavy).
* **Production Cost Traps:**
  * **Multi-Turn Chat History:** LLMs are stateless; every new turn re-sends previous turns as input tokens.
  * **Large System Prompts & RAG:** Repeatedly sending large context burns input tokens *(Fix: **Prompt Caching** reuses KV states for 50–90% discounts)*.
  * **Tokenization Tax:** Non-English apps pay 3x–5x more for the same content.

### How Tokens Drive Latency
* **TTFT (Time To First Token):** Delay before the first token appears. Driven by **Input tokens** (prefill + KV cache build).
* **TPOT (Time Per Output Token):** Average time per generated token. Driven by **Output tokens**.

$$\text{Total Latency} = \text{TTFT} + (\text{Output Tokens} \times \text{TPOT})$$

* **Engineering Takeaway:** Keeping outputs concise (`max_tokens`, tight prompts) cuts both **cost** and **total latency**.

---

## 6. Spelling & Math Failures (and Solutions)

### Why They Happen
* **Spelling Failures (e.g., counting `'r'` in `"strawberry"`):** The model sees subword Token IDs (`["str", "aw", "berry"]`), not individual letters. Counting letters inside opaque IDs relies on memorization.
* **Math Failures (e.g., `3847 + 9182`):** Inconsistent BPE digit splits (`["384", "7"]` vs `["91", "82"]`) destroy **place-value alignment** (ones, tens, hundreds), making arithmetic and carry-overs error-prone.

### Engineering Solutions
1. **Tokenizer-Level Fix (`1 Digit = 1 Token`):**
   * Pre-tokenization blocks BPE from merging digits. Each digit stays a single-byte UTF-8 token (`'0'` = `48` to `'9'` = `57`, so no clash with control bytes `0–31`).
   * `3847` → `["3", "8", "4", "7"]` and `9182` → `["9", "1", "8", "2"]`, preserving clean place-value alignment.
2. **Application-Level Fix (Tool Calling / Agentic Systems):**
   * Never rely on a pure LLM for exact math or character counting in production.
   * Modern chatbots (ChatGPT, Gemini, Claude) act as **Agentic Systems**: the LLM writes Python code (e.g., `"strawberry".count("r")` or `3847 * 9182`), runs it in a **Python Sandbox**, and uses the exact result to respond.
3. **Prompting Fallback (No Tools):**
   * Ask the model to spell out the word with spaces (`"s t r a w b e r r y"`) so each character becomes a separate token before counting.