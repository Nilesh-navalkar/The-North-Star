# Tokens and Context

Before an LLM can process text, that text has to be converted into **tokens**.

Understanding tokens and context explains a surprising amount about how modern AI systems behave.

---

## What is a Token?

A token is a piece of text that a model processes.

A token can be:

* A whole word
* Part of a word
* Punctuation
* Whitespace
* A symbol

For example, a sentence might be split roughly like:

```text
"AI is useful!"

        ↓

["AI", " is", " useful", "!"]
```

The exact tokenization depends on the model's tokenizer.

So don't think:

```text
1 word = 1 token
```

It's not that simple.

---

## Why Do Models Use Tokens?

Neural networks operate on numerical representations rather than raw text.

The rough pipeline is:

```text
Text
 ↓
Tokenizer
 ↓
Tokens
 ↓
Token IDs
 ↓
Numerical representations
 ↓
Model
```

For example:

```text
"Hello world"

      ↓

["Hello", " world"]

      ↓

[15496, 995]
```

The actual IDs depend on the tokenizer.

The important part is:

> **The model doesn't directly process the characters you typed.**

It processes numerical representations derived from tokens.

---

## Tokens Affect Cost

When using hosted AI APIs, usage is commonly measured partly in tokens.

A request can involve:

```text
Input tokens
+
Output tokens
=
Total tokens
```

For example:

```text
Input:   2,000 tokens
Output:    500 tokens
--------------------
Total:   2,500 tokens
```

Depending on the provider and model, input and output may have different prices.

This matters when building applications.

Sending a massive amount of unnecessary context every time can become:

* Expensive
* Slower
* Less reliable

---

## What is Context?

**Context is the information available to the model for the current generation.**

That can include:

* System instructions
* User messages
* Conversation history
* Documents
* Retrieved information
* Tool results
* Code
* Images
* Other model-specific inputs

A simplified view:

```text
┌─────────────────────────────┐
│          Context            │
│                             │
│ System instructions         │
│ Conversation                │
│ User request                │
│ Documents                   │
│ Retrieved information       │
│ Tool results                │
│                             │
└──────────────┬──────────────┘
               ↓
              LLM
               ↓
            Output
```

The model generates its response based on what is available in that context.

---

## Context Window

A model has a maximum amount of context it can process at once.

This is called its **context window**.

For example, conceptually:

```text
Context window
┌──────────────────────────────────────────┐
│ System │ History │ User │ Docs │ Tools  │
└──────────────────────────────────────────┘
```

If the available context exceeds the model's limit, something has to happen.

Depending on the application, older content may be:

* Removed
* Truncated
* Summarized
* Retrieved selectively
* Never included in the first place

Context windows vary significantly between models and can change over time, so don't design systems around a hardcoded assumption that "models support X tokens."

---

## Bigger Context ≠ Better Context

This is one of the most important lessons.

Suppose you need to answer a question about one function in a 500,000-line codebase.

You could try:

```text
Entire codebase
      ↓
     LLM
```

But more context isn't automatically more useful.

A better system might do:

```text
Question
   ↓
Find relevant files/functions
   ↓
Retrieve relevant context
   ↓
LLM
   ↓
Answer
```

This is one of the ideas behind **RAG** and repository-aware AI coding tools.

> **The goal is not maximum context. The goal is maximum useful context.**

---

## Context Quality Matters

Imagine asking:

> "Why is this API returning 500?"

with:

```text
20 pages of unrelated documentation
+ 15 previous conversations
+ 8 irrelevant log files
+ 3 copies of the same code
```

You technically gave the model a lot of information.

You did not necessarily give it **useful context**.

Good context is:

* Relevant
* Accurate
* Current
* Well-structured
* Not unnecessarily repetitive

Bad context can make an otherwise capable model perform worse.

---

## Context Engineering

**Context engineering** is the practice of designing what information an AI system receives, when it receives it, and how it is structured.

Instead of thinking only:

> "What prompt should I write?"

you start thinking:

> "What does the model actually need to see to solve this problem?"

A context might contain:

```text
System instructions
        +
User request
        +
Relevant history
        +
Relevant documents
        +
Tool results
        +
Structured data
        ↓
       LLM
```

This becomes especially important for:

* AI coding assistants
* RAG systems
* Agents
* Long-running workflows
* Enterprise AI applications

---

## Context vs Memory

These terms are often confused.

### Context

Information available to the model **right now**.

### Memory

Information deliberately stored so it can potentially be used **later**.

For example:

```text
Conversation
     ↓
Current context
     ↓
LLM
```

versus:

```text
Conversation
     ↓
Extract useful information
     ↓
Persistent storage
     ↓
Future conversation
     ↓
Retrieve memory
     ↓
Context
     ↓
LLM
```

Memory is therefore usually a **system-level feature**, not simply a property of the model.

---

## Context vs Training Data

Another important distinction.

### Training

The model learns patterns from its training data.

```text
Training data
     ↓
Training
     ↓
Model parameters
```

### Context

Information provided during inference.

```text
Prompt + Context
       ↓
   Trained model
       ↓
      Output
```

Giving a model a document in the prompt does **not** normally retrain the model on that document.

This is why RAG can provide current or private information without changing the underlying model.

---

## Why Long Conversations Eventually Get Weird

Consider a conversation that has gone on for hundreds of messages.

The application may eventually have to deal with:

```text
Message 1
Message 2
Message 3
...
Message 900
```

Trying to send everything every time can be expensive and may exceed the context window.

Applications can therefore use strategies such as:

### Truncation

Remove older messages.

### Summarization

Compress older conversation into a shorter representation.

```text
100 messages
     ↓
Summary
     ↓
Current context
```

### Retrieval

Store information externally and retrieve only relevant pieces.

```text
Conversation history
       ↓
    Storage
       ↓
Retrieve relevant information
       ↓
     Context
```

### Structured state

Instead of relying on raw conversation history, maintain explicit state:

```text
User preferences
Current task
Completed steps
Pending steps
Important facts
```

The right strategy depends on the application.

---

## Context and Agents

Context becomes even more important when an AI system is using tools.

An agent might produce:

```text
User request
      ↓
LLM
      ↓
Tool call
      ↓
Tool result
      ↓
LLM
      ↓
Another tool call
      ↓
Tool result
      ↓
LLM
```

Each step can add information to the context.

A poorly designed agent can therefore fill its context with:

* Repeated tool results
* Irrelevant history
* Large documents
* Verbose logs
* Previous failed attempts

Good agent design includes deciding **what should remain in context and what should not**.

---

## Context and RAG

RAG exists partly because you usually don't want to put an entire knowledge base into the context.

Instead:

```text
User question
      ↓
Search knowledge base
      ↓
Relevant chunks
      ↓
Context
      ↓
LLM
      ↓
Answer
```

This allows the application to provide targeted information.

See:

→ `rag.md`

---

## Context and Coding

AI coding tools are a great example.

Suppose you're asking:

> "Fix this bug."

Useful context might include:

```text
Buggy function
Related functions
Relevant types
Error message
Relevant tests
Configuration
Recent changes
```

Not necessarily:

```text
Entire repository
Entire Git history
Every dependency
Every documentation file
Every log ever generated
```

A good coding assistant therefore needs to **select context intelligently**.

This is why modern AI development is not simply:

> "Put an LLM in VS Code."

The interesting engineering problem is often:

> **How do we give the model the right parts of the codebase at the right time?**

---

## Context Is Not Permanent

A common misconception is:

> "I told the AI something earlier, so it knows it forever."

Not necessarily.

The model can only use information that is available to it through the current interaction or through some external memory/state mechanism.

A useful mental model:

```text
                 ┌──────────────┐
                 │ Persistent   │
                 │ Memory/Data  │
                 └──────┬───────┘
                        │
                     Retrieve
                        ↓
User ────────→ Context ────────→ LLM
                  ↑               │
                  │               ↓
              Tool results ←── Tool calls
```

The **application** decides what gets put into context.

---

## The Context Budget

When designing an AI system, think of context as a limited resource.

You have:

```text
Context budget
├── Instructions
├── User request
├── Conversation
├── Retrieved data
├── Tool results
└── Output requirements
```

Every unnecessary piece of information competes for space.

This doesn't mean:

> "Always make context as small as possible."

It means:

> **Use the context budget deliberately.**

Sometimes a large amount of context is exactly what the task needs.

---

## Practical Rules

### 1. Give the model relevant information

More information isn't automatically better.

### 2. Prefer structured context

Tables, JSON, clearly separated sections and explicit metadata can be easier to work with than an enormous blob of text.

### 3. Don't duplicate information

Repeated context wastes tokens and can create confusion.

### 4. Retrieve instead of stuffing

If you have a large knowledge base, retrieve relevant information instead of sending everything.

### 5. Keep dynamic information current

Don't rely on stale context when the underlying data changes.

### 6. Treat tool output as context

Large API responses and logs can consume enormous amounts of context.

### 7. Design for failure

Decide what happens when relevant information doesn't fit.

---

## The Mental Model

Think of an LLM as operating inside a temporary workspace:

```text
              CONTEXT WINDOW
┌─────────────────────────────────────┐
│                                     │
│ Instructions                        │
│ Conversation                        │
│ User request                        │
│ Relevant knowledge                  │
│ Tool results                        │
│ Code / documents                    │
│                                     │
└──────────────────┬──────────────────┘
                   ↓
                  LLM
                   ↓
                Output
```

The model's capabilities matter.

But **what you put into that workspace matters just as much**.

---

## TL;DR

* Text is converted into tokens before being processed.
* Tokens are not the same as words.
* Context is the information available to the model during an interaction.
* A context window limits how much information can be processed at once.
* Bigger context doesn't automatically mean better results.
* Context quality and relevance matter.
* Memory is different from context.
* RAG and retrieval help provide relevant information without stuffing everything into the context.
* Agents and coding assistants need deliberate context management.
* Context engineering is ultimately about giving the model **the right information at the right time**.

**Don't ask: "How much context can I give the model?"**

Ask:

> **"What is the minimum useful context required to solve this problem well?"**
