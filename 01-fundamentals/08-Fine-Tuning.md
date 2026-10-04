# Fine-Tuning

Fine-tuning is the process of taking an existing trained model and training it further on a specific dataset.

The goal is usually to make the model behave better at a particular task, style, format, or domain.

The key distinction:

> **RAG changes what the model can access. Fine-tuning changes how the model behaves.**

---

## The Basic Idea

A foundation model starts with broad capabilities:

```text
Large training dataset
        ↓
   Pre-training
        ↓
 Foundation model
```

Fine-tuning adds another training stage:

```text
Foundation model
       ↓
Task-specific dataset
       ↓
   Fine-tuning
       ↓
Specialized model
```

You are not normally training a model from scratch.

You're adapting an existing one.

---

# A Simple Example

Suppose you have a customer-support model.

You want it to consistently respond in your company's preferred style.

You could provide examples:

```text
Customer:
"My payment failed."

Ideal response:
"Sorry about that. Please retry the payment once.
If it still fails, provide the transaction ID and
we'll investigate it."
```

Thousands of high-quality examples like this can be used to fine-tune a model.

The objective is to make the model better at producing the desired behavior.

---

# What Fine-Tuning Is Good For

Fine-tuning can be useful for:

* Consistent output style
* Specialized task behavior
* Classification
* Structured responses
* Domain-specific terminology
* Following particular formats
* Adapting behavior to a specific use case
* Improving performance on a narrow task

For example:

```text id="w7x0l5"
Input
  ↓
Fine-tuned model
  ↓
Company-specific classification
```

The model may become much better at that particular task than a general-purpose model with prompting alone.

---

# What Fine-Tuning Is NOT

Fine-tuning is often misunderstood as:

> "Teach the model all my company data."

That's usually not the right mental model.

If you have:

```text id="a6t6hi"
10,000 company documents
```

and those documents change regularly, fine-tuning is generally not the natural solution.

RAG is usually better:

```text id="k0tb3v"
Documents
 ↓
Retrieval
 ↓
Relevant context
 ↓
LLM
```

Fine-tuning is about **behavior**.

RAG is about **knowledge available at runtime**.

---

# Fine-Tuning vs RAG

This distinction is worth remembering.

| Goal                                       | Better starting point |
| ------------------------------------------ | --------------------- |
| Give model private documents               | RAG                   |
| Give model frequently changing information | RAG                   |
| Search a knowledge base                    | RAG                   |
| Provide citations                          | RAG                   |
| Change response style                      | Fine-tuning           |
| Teach a specialized task                   | Fine-tuning           |
| Consistent structured behavior             | Fine-tuning may help  |
| Adapt to domain-specific patterns          | Fine-tuning may help  |

Sometimes you use both:

```text id="q90hfi"
Fine-tuned model
       +
      RAG
       ↓
Specialized behavior
+
External knowledge
```

---

# Fine-Tuning Dataset

Fine-tuning is heavily dependent on the quality of the training examples.

A dataset might look conceptually like:

```json id="n2v9z0"
{
  "input": "Classify this support ticket: login fails",
  "output": "AUTHENTICATION"
}
```

Or:

```json id="a9cz1c"
{
  "input": "Explain this error to a junior developer",
  "output": "The application cannot connect to..."
}
```

The exact dataset format depends on the model and training framework.

The important part is the relationship:

```text
Input → Desired behavior/output
```

---

# Data Quality Matters

Bad examples produce bad specialization.

For example:

```text id="q5m2ba"
Input:
"Customer can't login"

Output:
"Probably a network issue."
```

If your dataset contains thousands of incorrect examples, fine-tuning doesn't magically fix them.

A useful dataset should be:

* Correct
* Relevant
* Consistent
* Representative
* Diverse enough
* Free from unnecessary noise

In many cases:

> **A smaller dataset of excellent examples is more useful than a huge dataset of garbage.**

---

# Fine-Tuning Workflow

A simplified workflow:

```text id="4v3xvb"
Define task
    ↓
Collect examples
    ↓
Clean data
    ↓
Split dataset
    ↓
Fine-tune model
    ↓
Evaluate
    ↓
Compare against baseline
    ↓
Deploy if useful
```

The **baseline comparison** matters.

If prompting the original model already solves the problem well, fine-tuning may not be worth the effort.

---

# Don't Fine-Tune First

A sensible progression is often:

```text id="y1v6hr"
Prompting
   ↓
Better context
   ↓
RAG / tools
   ↓
Evaluation
   ↓
Fine-tuning
```

---

# Parameter-Efficient Fine-Tuning

Full fine-tuning can require significant compute and memory.

Instead, you can modify only a small portion of the model's parameters.

This is called **Parameter-Efficient Fine-Tuning (PEFT)**.

One popular approach is **LoRA**.

---

# LoRA

LoRA stands for **Low-Rank Adaptation**.

Instead of updating the entire model, LoRA adds relatively small trainable components.

Conceptually:

```text id="5g2v2a"
Original model
   │
   ├── Mostly unchanged
   │
   └── Small trainable adaptation
             ↓
       Specialized behavior
```

This can make adaptation significantly cheaper than updating every parameter.

You don't need to memorize the mathematics to understand the architecture.

The important idea is:

> **Adapt a large model by training a much smaller set of additional parameters.**

LoRA is one of several PEFT techniques.

The deeper implementation belongs later in the learning path rather than this fundamentals file.

---

# Fine-Tuning Doesn't Give the Model a Database

Suppose you fine-tune a model using:

```text id="i7b29g"
Product:
iPhone 17

Price:
₹99,999
```

That does not mean the model now has a reliable database containing:

```text id="6h7sgu"
iPhone 17 → ₹99,999
```

The information becomes part of learned model behavior/patterns.

It is not a replacement for a database.

For exact, current values:

```text id="eqm7r5"
Database / API / RAG
```

is generally more appropriate.

---

# Fine-Tuning Can Improve Consistency

One useful property of fine-tuning is reducing the amount of prompting needed to get a particular behavior.

Without fine-tuning:

```text id="h4xj56"
Large prompt
+
Many examples
+
Instructions
      ↓
Model
```

With a specialized model:

```text id="2c8jwm"
Shorter prompt
      ↓
Fine-tuned model
      ↓
Desired behavior
```

This doesn't mean prompting becomes irrelevant.

It means some behavior can be encoded into the model's learned parameters.

---

# Fine-Tuning Can Also Go Wrong

Possible problems include:

### Overfitting

The model becomes too specialized to the training examples.

### Poor data

The model learns incorrect or undesirable behavior.

### Catastrophic forgetting

Aggressive specialization can degrade capabilities that were useful before.

### Bias amplification

Bad patterns in the dataset can become stronger.

### Evaluation problems

The model may look better on training examples but perform worse on real-world inputs.

### Cost and maintenance

Training, hosting, and updating a specialized model can add operational complexity.

---

# When Should You Consider Fine-Tuning?

Consider it when:

* Prompting isn't consistently achieving the required behavior.
* The task is narrow and repeatable.
* You have enough high-quality examples.
* The desired behavior is stable.
* You can evaluate the improvement.
* The cost of specialization is justified.

---

# A Practical Decision Tree

```text id="x8p9eq"
What problem are you solving?
          │
          ▼
Need external/current knowledge?
       │          │
      Yes         No
       ↓           ↓
      RAG      Need external action?
                   │
                Yes│   No
                   ↓
                 Tools

                   ↓
          Need different behavior?
                │       │
               Yes      No
                ↓        ↓
          Try prompting  Done

                ↓
       Prompting insufficient?
                │
               Yes
                ↓
          Consider fine-tuning
```

And always evaluate before and after.

---

# The Mental Model

Think of the major techniques like this:

```text id="7nq6u3"
Prompting
→ Tell the model what you want.

RAG
→ Give the model relevant information.

Tools
→ Give the model capabilities.

Fine-tuning
→ Change how the model behaves.
```

These aren't mutually exclusive.

A production system may use all four.

---

# TL;DR

* Fine-tuning adapts an existing model through additional training.
* It changes model behavior rather than simply providing runtime knowledge.
* High-quality training examples are critical.
* Fine-tuning is useful for specialized, repeatable behavior.
* RAG is generally better for changing/private knowledge.
* LoRA is a popular parameter-efficient fine-tuning technique.
* Fine-tuning can introduce overfitting, bias, forgetting, and maintenance costs.
* Always compare against a baseline.
* Don't fine-tune simply because you can.

> **Prompt it first. Give it context. Give it tools. Measure the problem. Fine-tune when the evidence says you actually need to.**
