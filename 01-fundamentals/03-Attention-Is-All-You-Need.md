# Attention

Attention is one of the key mechanisms behind modern Transformer-based models.

The basic idea is surprisingly simple:

> **When processing one part of the input, the model can look at other parts and determine which ones are relevant.**

This ability is a huge part of why modern language models can work with context.

---

## The Problem Attention Solves

Consider:

```text id="7qj9d2"
The dog chased the cat because it was fast.
```

What does **"it"** refer to?

A model needs to understand relationships between different parts of the sentence.

The relevant information isn't necessarily sitting immediately next to the word being processed.

Now consider something longer:

```text id="m2b7wp"
The developer deployed the application after fixing the
database connection issue because it was causing requests
to fail intermittently.
```

What does **"it"** refer to?

The model needs to consider the surrounding context and determine which parts are relevant.

Attention provides a mechanism for doing this.

---

## The Core Idea

Instead of processing every token in complete isolation, the model can assign different levels of importance to other tokens.

Conceptually:

```text id="z1l0qf"
"The developer deployed the application
 after fixing the database connection issue."

                    ↓

             What matters here?
                    ↓

developer        ███
application      █████
database         █████████
connection       ██████████
issue            ███████
```

The actual mechanism is much more mathematical than this.

But the intuition is:

> **The model learns which pieces of the available context are useful for understanding each token.**

---

## Self-Attention

Modern LLMs primarily use a mechanism called **self-attention**.

"Self" means the model is looking at relationships **within the same sequence**.

For example:

```text id="7u6jz3"
The cat sat on the mat
```

When processing one token, the model can consider the other tokens in the sequence.

Conceptually:

```text id="n3v7w1"
The   cat   sat   on   the   mat
 ↓    ↓     ↓     ↓    ↓     ↓
 └──────── relationships ──────┘
```

Each token can attend to other tokens.

---

## Queries, Keys and Values

This is where the technical terminology begins.

Self-attention uses three learned transformations:

* **Query (Q)**
* **Key (K)**
* **Value (V)**

A useful analogy is a search system.

### Query

> "What information am I looking for?"

### Key

> "What kind of information do I contain?"

### Value

> "Here is the actual information."

Conceptually:

```text id="6d3kqv"
Query
  ↓
Compare against Keys
  ↓
Determine relevance
  ↓
Retrieve weighted Values
  ↓
Updated representation
```

The model learns how to construct and use these representations during training.

---

## A Simplified Example

Suppose we have:

```text id="r4m1xk"
"The animal didn't cross the road because it was tired."
```

When processing `"it"`, the model might assign different attention weights to the surrounding tokens.

Conceptually:

```text id="f5yq6n"
The       → low
animal    → high
didn't    → low
cross     → low
the       → low
road      → medium
because   → low
it        → current token
was       → low
tired     → high
```

These aren't literal human-style thoughts.

They're learned numerical relationships.

The model uses these relationships to construct a better representation of the current token.

---

## The Attention Formula

At a high level, scaled dot-product attention is:

```text id="j7h2fz"
Attention(Q, K, V)
=
softmax(QKᵀ / √dₖ)V
```

The important pieces are:

```text id="h0y6nw"
QKᵀ
 ↓
Compare queries with keys

softmax(...)
 ↓
Turn scores into weights

× V
 ↓
Combine information according to those weights
```

The result is a representation containing information gathered from the relevant parts of the sequence.

---

## Why Divide by √dₖ?

The `√dₖ` term scales the attention scores.

Without appropriate scaling, dot products can become large as the dimensionality increases, which can make the softmax behave poorly.

You don't need to worry about this when using an LLM.

But it's useful to know that the formula isn't arbitrary.

---

## Multiple Attention Heads

Modern Transformers don't usually perform one single attention calculation.

They use **multiple attention heads**.

Conceptually:

```text id="p8n2fv"
                Input
                  │
       ┌──────────┼──────────┐
       ↓          ↓          ↓
    Head 1      Head 2      Head 3     ...
       │          │          │
       └──────────┼──────────┘
                  ↓
              Combined
                  ↓
               Output
```

Different heads can learn different types of relationships.

For example, one head might become useful for:

* Syntactic relationships

Another might capture:

* Long-range dependencies

Another might capture:

* Positional or structural patterns

Don't interpret this too literally.

We don't manually assign:

> "Head 7 is the grammar head."

The model learns useful representations during training.

---

## Attention Happens in Layers

A Transformer isn't just one attention operation.

A modern Transformer consists of many layers.

Very roughly:

```text id="f5q9mw"
Tokens
  ↓
Embeddings
  ↓
Transformer layer
  ├── Attention
  └── Feed-forward network
  ↓
Transformer layer
  ├── Attention
  └── Feed-forward network
  ↓
...
  ↓
Output
```

Each layer can progressively transform the representations.

Early layers may capture relatively simple patterns.

Later layers can represent increasingly complex relationships.


---

## Why Attention Was Such a Big Deal

Before Transformers became dominant, sequence models such as RNNs and LSTMs were commonly used for language tasks.

They processed sequences more sequentially, which made handling long-range relationships and large-scale training more difficult.

Transformers introduced an architecture that could process relationships between many tokens using attention.

This made large-scale training dramatically more practical.

The 2017 paper:

**"Attention Is All You Need"**

introduced the Transformer architecture.

That architecture became the foundation for most modern LLMs.

---

## Attention Isn't the Same as Human Attention

This is an important distinction.

When we say:

> "The model pays attention to this word."

we are using human-friendly language.

The model isn't consciously focusing on something.

Attention is a mathematical operation that computes relationships and weighted combinations between representations.

So:

```text
Human attention
≠
Transformer attention
```

The terminology is useful.

The analogy has limits.

---

## Attention and Context

Remember the previous document:

> Context is the information available to the model.

Attention helps the model determine **relationships within that context**.

Think:

```text id="m5h6rd"
Context
   ↓
Tokens
   ↓
Attention
   ↓
Relationships between tokens
   ↓
Better representations
   ↓
Prediction
```

This is why context isn't merely a bag of information.

The model can process relationships between different pieces of that information.

---

## Attention and Long Context

A model having a large context window does not mean it automatically uses every piece of information equally well.

For example:

```text id="e2q4g9"
Context:

[Relevant information]

[500 pages of unrelated information]

[Another relevant detail]
```

The model has access to the information, but retrieving the important relationships can still be difficult.

This is one reason why:

* Context selection
* Retrieval
* Chunking
* Reranking
* Context organization

matter in real AI systems.

A larger context window is useful.

It isn't a replacement for good context engineering.

---

## Causal Attention

For autoregressive language models, there is an important restriction:

> **When predicting the next token, the model cannot look into the future.**

Consider:

```text id="m8b4yq"
The cat sat on the ___
```

When predicting the missing next token, the model can use:

```text id="k3q2x8"
The
cat
sat
on
the
```

but not the token it is supposed to predict.

This is achieved through **causal masking**.

Conceptually:

```text id="b5p9xk"
          The  cat  sat  on  the
The       ✓    ✗    ✗    ✗    ✗
cat       ✓    ✓    ✗    ✗    ✗
sat       ✓    ✓    ✓    ✗    ✗
on        ✓    ✓    ✓    ✓    ✗
the       ✓    ✓    ✓    ✓    ✓
```

`✓` = allowed to attend

`✗` = masked

This preserves the autoregressive nature of next-token generation.

---

## Attention Is Not Everything

It's tempting to think:

```text id="r7d4b2"
LLM
=
Attention
```

No.

Attention is one major component of a Transformer.

A simplified Transformer block contains things such as:

```text id="g1s9f3"
Input
  ↓
Self-Attention
  ↓
Feed-Forward Network
  ↓
Normalization / residual connections
  ↓
Output
```

Real architectures contain considerably more detail and variations.

Attention is important, but it is not the entire model.

---

## The Big Picture

Connect this with what we've already learned:

```text id="q0r5wm"
Text
 ↓
Tokenizer
 ↓
Tokens
 ↓
Embeddings
 ↓
Transformer layers
 │
 ├── Attention
 │
 ├── Feed-forward computation
 │
 └── ...
 ↓
Output probabilities
 ↓
Next token
 ↓
Repeat
```

So when an LLM generates an answer, it isn't simply searching for a matching sentence.

It is repeatedly transforming representations of the current context and predicting what should come next.

---

## TL;DR

* Attention lets a model compute relationships between tokens.
* Self-attention looks at relationships within the same sequence.
* Queries, Keys and Values are the core components of the attention mechanism.
* Attention produces weighted combinations of information.
* Multiple attention heads allow different relationship patterns to be learned.
* Transformer models stack many layers of these operations.
* Causal masking prevents autoregressive models from looking at future tokens.
* Attention is a mathematical mechanism, not consciousness.
* Large context helps, but relevant context matters more.

The simplest mental model:

> **Tokens give the model pieces of information. Attention helps the model determine how those pieces relate to each other.**
