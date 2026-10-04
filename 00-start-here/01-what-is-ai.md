# Classical Programming

Every software you've written so far follows this model.

```text
Input
   │
   ▼
Rules (written by you)
   │
   ▼
Output
```

## But Some Problems Don't Have Rules

Suppose I show you these images:

```text
🐶 🐱 🐶 🐱 🐱 🐶
```

Can you explain exactly how you recognize a cat?

You might say:

- Pointy ears

Then I show a folded-ear cat.

Then you say:

- Whiskers

Then I show a tiger.

Then:

- Face shape

Then a lion.

Every rule has exceptions.

Humans recognize patterns.  
They don't consciously execute thousands of explicit rules.

So instead of writing rules...

> What if we let the computer discover them?

## Enter Machine Learning

We flip programming upside down.

Instead of:

```text
Input
+
Rules
=
Output
```

We do:

```text
Input
+
Correct Output
=
Computer learns Rules
```

### Example

We feed:

```text
Image A → Cat
Image B → Dog
Image C → Cat
Image D → Dog
...
```

The computer slowly builds an internal mathematical model.

Instead of writing:

```python
if ears == 2:
```

It learns something much richer.

It learns:

> "Images with these kinds of visual patterns usually correspond to cats."

The "rules" are no longer written by humans.  
They are learned from data.

It isn't memorizing.  
It is learning patterns.

## So What Is AI?

```text
Artificial Intelligence
        │
        ├─────────────── Rule-based AI
        │
        └─────────────── Machine Learning
                               │
                               └──────────── Deep Learning
                                                 │
                                                 ├────────── Computer Vision
                                                 ├────────── Speech
                                                 └────────── Generative AI
                                                    ├── LLMs
                                                    ├── Image Models
                                                    ├── Audio Models
                                                    └── Video Models
```

### Artificial Intelligence (AI)

AI is the broad goal.

**Definition:**

> Building systems that perform tasks requiring human-like intelligence.

- A chess engine from the 1980s is AI.
- A rule-based medical expert system is AI.
- A self-driving car is AI.
- ChatGPT is AI.

They're all different approaches toward the same goal.

### Machine Learning (ML)

Machine Learning is one way to achieve AI.

Instead of manually writing rules...

The computer learns rules from data.

Think:

```text
Data
   ↓
Learning Algorithm
   ↓
Model
```

After training:

```text
New Data
   ↓
Model
   ↓
Prediction
```

Examples:

- Email spam detection
- Loan approval
- Fraud detection
- Recommendation systems
- Stock prediction

### Deep Learning

Machine Learning worked well.

But for complex tasks...

- Images
- Speech
- Language
- Video

Traditional ML struggled because humans still had to decide which features (inputs) mattered.

For example, in image classification you might manually extract:

- Edge count
- Average color
- Texture
- Shape descriptors

Deep Learning changed this.

Instead of engineers designing useful features, a deep neural network learns both the features and the final prediction directly from raw data.

```text
Image
   ↓
Neural Network
   ↓
Learns Features Automatically
   ↓
Prediction
```

This leap is one reason deep learning transformed computer vision, speech recognition, and natural language processing.

## Then Came Generative AI

Traditional ML predicts something.

Examples:

```text
Image
   ↓
Cat or Dog
```

```text
Loan
   ↓
Approved or Rejected
```

```text
Email
   ↓
Spam or Not Spam
```

Notice something?

The output comes from a fixed set of choices.

Generative AI is different.

Instead of choosing from existing labels...

It creates entirely new content.

```text
Prompt
   ↓
Model
   ↓
Generated Text
```

or:

```text
Prompt
   ↓
Model
   ↓
Generated Image
```

or:

```text
Prompt
   ↓
Model
   ↓
Generated Code
```

This is why ChatGPT feels fundamentally different from a spam classifier.

---

## What is an LLM?

An **LLM (Large Language Model)** is a machine-learning model trained on huge amounts of text and other data to model language.

At a very simplified level:

```text
Context → Model → Predicted next token
```

Repeated many times, this allows the model to generate entire responses.

But underneath all the fancy interfaces, they're still models performing computation based on learned patterns.

If you want to understand how that actually works, see:

* `01-fundamentals/01-llms.md`
* `01-fundamentals/02-tokens-and-context.md`
* `01-fundamentals/03-Attention-Is-All-You-Need.md`

---

## The modern AI stack

As you progress through this repository, you'll encounter increasingly complex systems:

```text
                    AI Application
                         │
              ┌──────────┴──────────┐
              │                     │
           Workflow               Agent
              │                     │
              └──────────┬──────────┘
                         │
                       Tools
                         │
              ┌──────────┴──────────┐
              │                     │
             MCP                   APIs
              │                     │
              └──────────┬──────────┘
                         │
                        RAG
                         │
                  External Knowledge
                         │
                        LLM
                         │
                     AI Model
```

This isn't a strict architecture. It's a mental map.

You don't always need every layer.

In fact:

> **If a simple script solves the problem, don't build an agent.**

AI Forward is about learning what these pieces do **and knowing when not to use them**.

---
