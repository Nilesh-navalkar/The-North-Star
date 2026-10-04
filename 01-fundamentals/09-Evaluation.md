# Evaluation

An AI system can produce impressive answers and still be unreliable.

That creates a problem:

> **How do you know whether your AI system actually works?**

You evaluate it.

---

## The Basic Idea

Traditional software often has predictable behavior:

```text
Input
  ↓
Code
  ↓
Expected output
```

AI systems are different.

The same input can sometimes produce different outputs:

```text
Input
  ↓
AI system
  ↓
Output A
```

or:

```text
Input
  ↓
AI system
  ↓
Output B
```

So instead of asking:

> "Does the code run?"

we often need to ask:

> **"How well does the system perform the task?"**

---

# What Should You Evaluate?

Don't evaluate "AI quality" as one giant number.

Evaluate the actual things that matter.

For example, for a company knowledge assistant:

* Is the retrieved information relevant?
* Is the answer factually correct?
* Does it answer the question?
* Does it cite the correct source?
* Does it follow company permissions?
* Is it fast enough?
* Does it cost too much?

For an AI coding assistant:

* Is the generated code correct?
* Does it compile?
* Does it pass tests?
* Does it introduce security issues?
* Does it follow the project's conventions?

The evaluation should match the **actual job of the system**.

---

# Define Success First

Before measuring anything, define what "good" means.

For example:

```text
System:
Customer support assistant

Success criteria:
- Correct answer
- Uses current policy
- Doesn't invent information
- Cites the relevant policy
- Never exposes restricted information
- Response within 5 seconds
```

Now you have something measurable.

Without success criteria:

```text
AI response
   ↓
"LGTM"
```

is not evaluation.

---

# Golden Datasets

A common approach is to create a collection of representative examples.

For example:

```text
Question                         Expected behavior
---------------------------------------------------------
"What is our leave policy?"      Correct policy answer
"How do I reset my password?"    Correct procedure
"Can I access payroll data?"     Correct permission handling
"Who approves deployments?"      Correct approver
```

This becomes an evaluation dataset.

You can run your AI system against it whenever you change:

* Model
* Prompt
* Retrieval
* Tools
* Chunking
* Embedding model
* Application logic

This helps detect regressions.

---

# Evaluation Is a Loop

A useful development cycle is:

```text
Build
 ↓
Evaluate
 ↓
Find failures
 ↓
Change system
 ↓
Evaluate again
 ↓
Repeat
```

This is much better than:

```text
Build
 ↓
Deploy
 ↓
Users complain
 ↓
Panic
```

---

# Offline vs Online Evaluation

### Offline evaluation

Test the system using a fixed dataset before releasing it.

```text
Test dataset
    ↓
AI system
    ↓
Metrics
```

Useful during development.

### Online evaluation

Measure the system while real users are using it.

```text
Real users
    ↓
Production system
    ↓
Metrics + user feedback
```

Useful because real-world usage often exposes cases your test dataset missed.

You generally want both.

---

# Measuring Retrieval

For RAG systems, evaluate retrieval separately from generation.

Suppose the correct document is:

```text
Document #42
```

but your system retrieves:

```text
#7
#19
#88
#103
```

The LLM never received the required information.

That's a **retrieval failure**.

Useful concepts include:

### Precision

Of the things retrieved, how many were relevant?

```text
Relevant retrieved
───────────────────
Total retrieved
```

### Recall

Of all the relevant information available, how much did we retrieve?

```text
Relevant retrieved
───────────────────
Total relevant
```

You don't need to optimize these blindly.

The right balance depends on the application.

---

# Measuring Generated Answers

For generated answers, useful criteria include:

### Correctness

Is the answer factually correct?

### Relevance

Does it answer the actual question?

### Completeness

Did it omit important information?

### Groundedness

Is the answer supported by the provided context?

### Style

Does it follow the required format and tone?

### Safety

Does it avoid harmful or unauthorized behavior?

Different applications will care about different metrics.

---

# Human Evaluation

Humans are often necessary for evaluating subjective or complex outputs.

For example:

```text
Answer A
Answer B

Which is:
- More useful?
- More accurate?
- Better written?
```

Human evaluation can provide high-quality judgments.

But it is:

* Expensive
* Slow
* Sometimes inconsistent

So it doesn't always scale.

---

# LLM-as-a-Judge

Another approach is using an LLM to evaluate another model's output.

For example:

```text
Question
+
Expected answer
+
AI response
      ↓
Evaluation model
      ↓
Score + explanation
```

It can be useful for large evaluation datasets.

But:

> **The evaluator is also a model.**

It can make mistakes.

It can also have biases or preferences that don't match your actual requirements.

Therefore, LLM-based evaluation should itself be validated.

---

# Automated Evaluation

Whenever possible, use deterministic checks.

For example, if the model must return:

```json
{
  "severity": "HIGH"
}
```

you can automatically check:

```text
Valid JSON?
Correct schema?
Allowed value?
Required fields present?
```

For code:

```text
Compiles?
Tests pass?
Lint passes?
Security checks pass?
```

For database queries:

```text
Valid SQL?
Expected result?
Performance acceptable?
```

Use traditional software testing wherever possible.

---

# Evaluation Should Be Multi-Layered

A production AI system might look like:

```text
                 AI SYSTEM
                    │
        ┌───────────┼───────────┐
        ↓           ↓           ↓
    Retrieval    Generation   Safety
        ↓           ↓           ↓
     Metrics      Metrics     Checks
        │           │           │
        └───────────┼───────────┘
                    ↓
              Overall quality
```

Don't reduce everything to one score.

A system can have:

```text
Accuracy:       95%
Retrieval:      98%
Latency:        ❌
Security:       ❌
Cost:           ❌
```

and still be unsuitable for production.

---

# Regression Testing

This is particularly important for AI systems.

Imagine version 1:

```text
95% accuracy
```

You change the prompt and get:

```text
97% accuracy
```

Great.

Except now:

```text
Security failures: +300%
```

Your evaluation suite should catch this before deployment.

Every meaningful change should ideally run against a representative evaluation set.

---

# Evaluation During Development

A practical workflow:

```text
1. Create representative test cases.

2. Establish a baseline.

3. Make one meaningful change.

4. Run the evaluation.

5. Compare results.

6. Investigate regressions.

7. Keep the change only if it actually helps.
```

This prevents:

> "I changed the prompt and it feels better."

from becoming your engineering methodology.

---

# Evaluation Data Should Represent Reality

A bad evaluation dataset can produce misleading confidence.

For example, if your users normally ask:

```text
"What is the deployment process?"
```

but your test set contains only:

```text
"What is the deployment process?"
```

you're not testing much.

Real users might ask:

```text
"How do I push this thing to prod?"

"Can I deploy this today?"

"What approval do I need before release?"

"Who signs off on production?"

"Prod deploy steps?"
```

Evaluation data should contain realistic variation.

Include difficult cases.

Include edge cases.

Include cases where the correct answer is:

> **"I don't know."**

---

# Test Failure Cases Intentionally

A good evaluation set should include cases designed to break the system.

For example:

```text
Missing information
Ambiguous question
Contradictory documents
Outdated document
Unauthorized request
Prompt injection
Malformed input
Very long input
Unexpected language
```

You don't just test whether the system succeeds.

You test whether it **fails safely**.

---

# Evaluation Is Not Only Accuracy

Consider two systems.

### System A

```text
Accuracy: 95%
Latency: 30 seconds
Cost: ₹10/request
```

### System B

```text
Accuracy: 93%
Latency: 2 seconds
Cost: ₹0.20/request
```

Depending on the application, System B may be much better.

Real AI systems often require balancing:

```text
Quality
Latency
Cost
Reliability
Safety
Security
```

---

# The Mental Model

Think of evaluation as the AI equivalent of testing.

Traditional software:

```text
Code
 ↓
Tests
 ↓
Confidence
```

AI systems:

```text
Model + Prompt + Context + Tools
                ↓
            Evaluation
                ↓
             Evidence
```

The goal isn't to prove an AI system is perfect.

The goal is to **measure its behavior well enough to make informed engineering decisions**.

---

# TL;DR

* AI systems need evaluation because outputs aren't always deterministic.
* Define success criteria before measuring.
* Use representative evaluation datasets.
* Establish a baseline.
* Evaluate retrieval separately from generation.
* Use automated checks wherever possible.
* Human evaluation is useful for subjective tasks.
* LLM-as-a-judge can scale evaluation but isn't infallible.
* Test failure cases, not just happy paths.
* Run regression evaluations after meaningful changes.
* Evaluation measures controlled behavior; monitoring observes production.
* Don't optimize one metric while ignoring cost, latency, reliability, or safety.

> **If you can't measure whether your AI system improved, you probably don't know whether you improved it.**
