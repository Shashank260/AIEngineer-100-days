# 01. How Large Language Models Work

## 1. What is a Large Language Model?

A Large Language Model (LLM) is a language model trained on a large corpus of text data to learn linguistic patterns, contextual relationships, and generate meaningful text.

Modern LLMs predominantly use the Transformer architecture, which relies on the Self-Attention mechanism to capture contextual relationships between tokens.

An LLM does not explicitly understand language in the same way humans do. It learns statistical patterns and relationships from training data and uses them to predict subsequent tokens.

### Basic Processing Pipeline

```text
Input Text
    ↓
Tokenization
    ↓
Token IDs
    ↓
Token Embeddings
    ↓
Positional Information
    ↓
Transformer Blocks
    ↓
Linear Projection
    ↓
Logits → Probabilities
    ↓
Next Token Selection
```

## 2. Tokenization and Embeddings

### Tokenization

Input text is broken into smaller units called tokens. These units may represent complete words, subwords, characters, or other vocabulary units.

Each token is assigned a unique integer ID from the model's vocabulary.

### Token Embeddings

Token IDs are converted into dense numerical vectors using an embedding matrix.

If the vocabulary size is V and the embedding dimension is d, the embedding matrix has dimensions:

$$
E \in \mathbb{R}^{V \times d}
$$

Each token ID retrieves its corresponding embedding vector.

These embeddings are trainable parameters that learn useful representations during model training.

### Positional Information

Self-attention does not inherently encode the order of tokens. Therefore, Transformers need positional information.

In a standard additive positional embedding approach:

$$
X = E_{\text{token}} + E_{\text{position}}
$$

Different architectures use different positional mechanisms, such as sinusoidal encoding, learned positional embeddings, and Rotary Positional Embeddings (RoPE).

## 3. Transformer Architecture

A Transformer block primarily consists of two sublayers:

1. Multi-Head Self-Attention
2. Feed-Forward Neural Network (FFN)

These components are combined with residual connections and normalization.

### 3.1 Self-Attention

Self-Attention generates contextual representations by allowing each token to attend to other permitted tokens in the sequence.

For an input embedding matrix X, three representations are generated:

$$
Q = XW_Q
$$

$$
K = XW_K
$$

$$
V = XW_V
$$

- Query (Q): Represents what information a token is looking for.
- Key (K): Represents what information a token offers.
- Value (V): Contains the information that is aggregated.

Attention scores are calculated using Query-Key similarity:

$$
\text{Attention}(Q, K, V) = \text{Softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

The attention weights determine how much information each token receives from other tokens.

The result is a contextual representation of the input tokens.

### 3.2 Multi-Head Self-Attention

Instead of performing attention once, Multi-Head Attention performs multiple attention operations using separate trainable projection matrices.

Each head has its own Q, K, and V projections.

Different heads can learn different contextual relationships and attend to different patterns in the input.

Their outputs are concatenated and passed through an output projection:

$$
\text{MHA}(Q, K, V) = \text{Concat}(\text{head}_1, \ldots, \text{head}_h)W_O
$$

### 3.3 Feed-Forward Neural Network

The attention output is passed through a position-wise Feed-Forward Network.

A typical FFN consists of two linear transformations with a nonlinear activation function:

$$
\text{FFN}(x) = W_2\sigma(W_1 x + b_1) + b_2
$$

It processes each token's representation independently and helps the model learn more complex feature transformations.

### 3.4 Residual Connections and Layer Normalization

Residual connections allow the original representation to bypass a sublayer:

$$
y = x + \text{Sublayer}(x)
$$

Layer Normalization normalizes the features of each token representation using its mean and variance, followed by learnable scale and shift parameters.

It helps stabilize optimization and facilitates effective training of deep Transformer networks.

The attention and FFN sublayers are repeated across multiple Transformer blocks.

## 4. Language Modeling Objectives

There are two important language modeling approaches.

### 4.1 Autoregressive Language Modeling

An autoregressive model predicts the next token using previously available tokens.

The joint probability of a sequence is factorized as:

$$
P(x_1, \ldots, x_n) = \prod_{t=1}^{n} P(x_t \mid x_1, \ldots, x_{t-1})
$$

This is the fundamental objective behind GPT-style causal language models.

**Causal Masking**

Causal masking prevents a token from attending to future tokens.

For example:

| Query | T1 | T2 | T3 | T4 |
|---|---:|---:|---:|---:|
| T1 | 1 | 0 | 0 | 0 |
| T2 | 1 | 1 | 0 | 0 |
| T3 | 1 | 1 | 1 | 0 |
| T4 | 1 | 1 | 1 | 1 |

This prevents future information leakage during next-token prediction while retaining parallel processing of sequence positions during training.

### 4.2 Masked Language Modeling

Masked Language Modeling trains a model to predict missing or masked tokens using their surrounding context.

Example:

```text
Input:  The cat [MASK] on the mat.
Target: sat
```

Unlike causal language modeling, masked language modeling generally uses bidirectional attention, allowing the model to attend to both previous and subsequent tokens.

BERT is a well-known example.

## 5. Training: How Does an LLM Learn?

The model initially has randomly initialized parameters.

During training, it learns to improve its predictions by minimizing a loss function.

### Next-Token Prediction Example

Consider:

```text
Input:  The sky is blue
Target: sky is blue EOS
```

The input and target sequences are shifted by one token.

| Input position | Target position |
|---|---|
| The | sky |
| sky | is |
| is | blue |
| blue | EOS |

The model generates logits at every sequence position. These logits are compared against the corresponding target tokens using Cross-Entropy Loss.

$$
L = -\frac{1}{T} \sum_{t=1}^{T} \log P(x_{t+1} \mid x_{\leq t})
$$

### Backpropagation and Optimization

The training process follows:

1. Forward Pass: Model generates predictions.
2. Loss Calculation: Predictions are compared against ground-truth targets.
3. Backpropagation: Gradients of the loss with respect to model parameters are calculated.
4. Optimizer Update: Parameters are updated to minimize the loss.

$$
\theta_{\text{new}} = \theta_{\text{old}} - \eta \nabla_\theta L
$$

Backpropagation calculates gradients; the optimizer uses these gradients to update model parameters.

This process is repeated over many training batches and epochs.

## 6. Inference: How Does an LLM Generate Text?

During inference, the trained model receives an input sequence and predicts the next token.

Unlike training, there is no ground-truth next token available for the model to use.

The generation process is autoregressive:

```text
Input: The sky
       ↓
Transformer
       ↓
Predict: is
       ↓
Input: The sky is
       ↓
Transformer
       ↓
Predict: blue
       ↓
Input: The sky is blue
       ↓
Continue until stopping condition
```

### Logits and Probability Distribution

The final contextual representation is passed through a linear projection to generate vocabulary-sized logits.

$$
\text{logits} = h_t W^T + b
$$

Softmax converts these raw scores into a probability distribution:

$$
P(x_{t+1}) = \text{Softmax}(\text{logits})
$$

The probabilities sum to 1.

### Decoding Strategies

Different strategies can be used to select the next token:

- Greedy Decoding: Selects the token with the highest probability.
- Top-K Sampling: Restricts selection to the K highest-scoring tokens and samples from them.
- Top-P Sampling: Selects candidates based on cumulative probability and samples from the resulting distribution.

These are inference-time decoding strategies, not training objectives.

## 7. Training vs Inference

| Aspect | Training | Inference |
|---|---|---|
| Input | Training sequences | User-provided prompt |
| Targets | Ground-truth tokens | No future ground-truth tokens |
| Objective | Minimize prediction loss | Generate next token |
| Backpropagation | Yes | No |
| Parameter updates | Yes | No |
| Token generation | Parallel predictions across positions | Autoregressive generation |

## 8. Important Architectural and Modeling Trade-offs

1. **Causal vs Bidirectional Attention:** Causal attention supports autoregressive generation, whereas bidirectional attention captures context from both directions.

2. **Number of Attention Heads:** More heads provide multiple attention projections but increase computational and parameter requirements.

3. **Model Depth and Width:** Larger models can represent more complex patterns but require more memory and computational resources.

4. **Context Length:** Longer sequences allow more context but standard full self-attention has quadratic complexity with respect to sequence length.

5. **Decoding Strategy:** Greedy decoding is deterministic, whereas sampling introduces variation and diversity in generated text.

6. **Normalization and Residual Design:** Different normalization placements and residual designs influence training stability and optimization.

## 9. Conclusion

A Transformer-based LLM converts text into token IDs, retrieves token embeddings, incorporates positional information, and processes the sequence through multiple Transformer blocks.

Self-Attention enables contextual information exchange between tokens, while FFN layers transform their representations.

For autoregressive language modeling, the model learns to predict the next token using previous tokens. It is trained by minimizing Cross-Entropy Loss through backpropagation and optimizer updates.

During inference, it generates text iteratively by converting logits into probabilities and selecting subsequent tokens using a decoding strategy.

Thus, next-token prediction, combined with large-scale training and Transformer architecture, forms the foundation of modern generative language models.
