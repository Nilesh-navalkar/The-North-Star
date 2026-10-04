# Large Language Models (LLMs)

An LLM (Large Language Model) is a machine-learning model trained to understand and generate language.

Models such as GPT, Claude, Gemini, Llama and others are examples of LLMs.

But what is actually happening when you send one a message?

---

## The Short Version

At a very high level:

```text id="4r7q1a"
Training data
      ↓
  Training
      ↓
Learned parameters
      ↓
     LLM
      ↓
Context + prompt
      ↓
  Next-token prediction
      ↓
Generated output
```

The model isn't looking up a pre-written answer.

It uses patterns learned during training to predict what should come next given the current context.

---

## What Does "Language Model" Mean?

A language model estimates the likelihood of sequences of tokens.

For example:

```text id="g2d6pz"
"The capital of France is ___"
```

The model assigns probabilities to possible next tokens:

```text
Paris      → high probability
London     → low probability
Banana     → very low probability
```

The model then selects a token according to its decoding strategy.

That token becomes part of the context, and the process repeats.

```text id="x8v5ka"
"The capital of France is"
                  ↓
                "Paris"
                  ↓
"The capital of France is Paris"
                  ↓
                "and"
                  ↓
"The capital of France is Paris and"
                  ↓
                 ...
```

This happens extremely quickly.

---

## Does That Mean It's "Just Autocomplete"?

Technically, next-token prediction is at the core of generation.

But calling an advanced LLM "just autocomplete" is misleading.

To predict useful continuations across enormous amounts of data, the model has to learn complex statistical representations of:

* Language
* Syntax
* Concepts
* Relationships
* Patterns
* Code
* Facts present in its training data
* Different styles of reasoning and communication

So:

> **Next-token prediction is the mechanism. The capabilities that emerge from training can be much broader.**

---

## The Model Is Not a Database

This is one of the most important concepts to understand.

Suppose you ask:

> "What is the capital of France?"

The model isn't necessarily performing:

```text
Database lookup:
"France" → "Paris"
```

Instead, its parameters encode patterns learned during training.

You can think of the model as a giant collection of learned numerical relationships.

```text id="4m0s7j"
Training
   ↓
Learn patterns
   ↓
Adjust parameters
   ↓
Model
```

During inference:

```text id="x6t1bd"
Prompt + Context
       ↓
     Model
       ↓
Probability distribution
       ↓
Selected token
```

This distinction becomes extremely important when dealing with:

* Outdated information
* Private information
* Exact factual retrieval
* Databases
* RAG
* Tool calling

If the information needs to be reliably retrieved from an external source, **give the model access to that source** rather than expecting the model itself to be the source of truth.

---

## What Is Inside an LLM?

At a high level, an LLM contains:

### Parameters

Learned numerical values that encode patterns discovered during training.

Modern models can contain billions or more parameters.

You can roughly think of parameters as the model's learned internal configuration.

### Architecture

The mathematical structure that determines how information flows through the model.

Modern LLMs are predominantly based on the **Transformer** architecture.

### Tokenizer

Converts text into tokens that the model can process.

```text id="xqk0gr"
"Hello world!"
       ↓
   Tokenizer
       ↓
["Hello", " world", "!"]
       ↓
Numerical representations
```

Tokenization isn't necessarily one token per word.

A word can be:

```text
1 token
```

or:

```text
multiple tokens
```

depending on the tokenizer.

More on this in:

→ `tokens-and-context.md`

---

## Transformers

Most modern LLMs are based on the Transformer architecture.

The Transformer was a major breakthrough because it allowed models to process relationships between different parts of a sequence efficiently.

The key mechanism behind this is **attention**.

Very roughly:

```text
Tokens
  ↓
Embeddings
  ↓
Transformer layers
  ↓
Attention + neural network operations
  ↓
Output probabilities
```

The important thing to understand is:

> **Attention helps the model determine which parts of the available context are relevant to each other.**

→ `03-Attention-Is-All-You-Need.md`

---

## Training vs Inference

These are two completely different phases.

### Training

The model learns from data.

A simplified version:

```text id="gq3z6e"
Training data
      ↓
   Tokens
      ↓
     Model
      ↓
Prediction
      ↓
Compare with expected result
      ↓
Calculate error
      ↓
Update parameters
      ↓
Repeat... many, many times
```

Over huge amounts of training, the model's parameters are adjusted to reduce prediction error.

The result is a trained model.

### Inference

Inference is when you actually use the trained model.

```text id="b8f4ka"
Prompt
  ↓
Tokenizer
  ↓
Trained model
  ↓
Predicted token
  ↓
Next token
  ↓
...
  ↓
Response
```

During normal inference, the model isn't learning from your conversation by default.

It is **using** what it learned.

---

## Why Does the Model Sometimes Get Things Wrong?

Because generating a likely continuation is not the same thing as guaranteeing truth.

An LLM can produce:

* Incorrect facts
* Made-up references
* Incorrect calculations
* Confident explanations of things that don't exist
* Plausible but invalid code

This is commonly called **hallucination**.

The model can essentially say:

> "This sounds like the sort of thing that should be true."

…and be completely wrong.

That's why reliable AI systems often combine models with:

* Search
* Databases
* APIs
* Calculators
* Code execution
* Validation
* Human review

The model doesn't have to know everything.

**The system around it can provide what it lacks.**

---

## Why Can LLMs Write Code?

Code is language with strict structure and patterns.

During training, models can encounter enormous amounts of:

* Source code
* Documentation
* Examples
* Error messages
* Explanations
* Programming discussions

They can therefore learn patterns that allow them to generate and transform code.

But generated code isn't automatically correct.

For important software:

```text id="kq8q5f"
LLM
 ↓
Generate code
 ↓
Compile / run
 ↓
Tests
 ↓
Review
 ↓
Deploy
```

not:

```text
LLM → Production
```

---

## Why Do Different Models Behave Differently?

Two models can be given exactly the same prompt and produce very different results.

That's because they may differ in:

* Training data
* Architecture
* Model size
* Training techniques
* Fine-tuning
* Alignment
* Context window
* Reasoning capabilities
* Tool-use capabilities
* System instructions
* Sampling / decoding settings

There is no single property called **"how smart is the model?"**

A model might be excellent at coding but poor at another task.

This is why evaluation should be based on **your actual use case**.

→ `evaluation.md`

---

## Temperature and Randomness

When generating output, models can have multiple plausible next tokens.

For example:

```text
"The cat sat on the ___"

mat
floor
chair
bed
```

Generation settings can influence how deterministic or varied the output is.

A simplified intuition:

```text
Lower temperature
→ More predictable
→ Less variation

Higher temperature
→ More variation
→ More unpredictability
```

The exact behavior depends on the model and inference system.

Don't treat temperature as a magic "intelligence" slider.

It primarily affects **sampling behavior**.

---

## A Better Mental Model

Don't think:

```text id="f8q3qa"
LLM
=
Brain
```

Don't think:

```text id="u1z9sd"
LLM
=
Database
```

A better mental model is:

```text id="2t7xqf"
                ┌───────────────┐
Prompt ────────→│               │
Context ───────→│     LLM       │
                │               │
                └───────┬───────┘
                        ↓
                 Probabilities
                        ↓
                  Generated token
                        ↓
                  More generation
```

The model is extremely capable, but it is still a model operating on learned representations and the context you provide.

---

## LLMs Are Components, Not Complete Systems

A useful AI application often looks more like:

```text id="x0x4zq"
                    AI Application
                          │
              ┌───────────┼───────────┐
              ↓           ↓           ↓
             LLM         Data        Tools
              │           │           │
              └───────────┼───────────┘
                          ↓
                       Workflow
                          ↓
                        Human
```

The LLM might provide language understanding and generation.

The surrounding system can provide:

* Current information
* Private data
* Deterministic computation
* External actions
* Permissions
* Validation
* Business logic
* Human oversight

This is the foundation of almost everything that follows in AI Forward.

---

## TL;DR

An LLM:

1. Is trained on large amounts of data.
2. Learns patterns by adjusting numerical parameters.
3. Processes text as tokens.
4. Uses Transformer-based computation, including attention.
5. Generates output one token at a time.
6. Can exhibit surprisingly broad capabilities.
7. Can still confidently produce incorrect information.
8. Works best as part of a larger system when reliability matters.