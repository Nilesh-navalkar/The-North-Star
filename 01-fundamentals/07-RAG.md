# Retrieval-Augmented Generation (RAG)

LLMs know a lot.

But they don't automatically know:

* Your company's internal documentation
* Your private database
* A document you uploaded yesterday
* Information that changed after training
* Every detail in a large knowledge base

One solution is **Retrieval-Augmented Generation (RAG)**.

> **Instead of teaching the model everything, retrieve the relevant information and give it to the model when needed.**

---

## The Basic Idea

Without RAG:

```text
User question
      ↓
     LLM
      ↓
    Answer
```

With RAG:

```text
User question
      ↓
   Retrieve
      ↓
Relevant information
      ↓
     LLM
      ↓
    Answer
```

The model gets additional context before generating its answer.

---

# A Simple Example

Imagine your company has 10,000 internal documents.

A developer asks:

```text
"What is our production deployment process?"
```

You could dump all 10,000 documents into the model.

Obviously, don't.

Instead:

```text
Question
   ↓
Search company knowledge
   ↓
Find relevant documents
   ↓
Give those documents to LLM
   ↓
Generate answer
```

The LLM doesn't need the entire company knowledge base.

It needs the **relevant pieces**.

---

# The Typical RAG Pipeline

A basic RAG system has two stages.

## 1. Indexing

Prepare the knowledge before users ask questions.

```text
Documents
   ↓
Extract text
   ↓
Split into chunks
   ↓
Create embeddings
   ↓
Store
```

Usually:

```text
Documents
   ↓
Chunks
   ↓
Embedding model
   ↓
Vectors
   ↓
Vector database
```

---

## 2. Retrieval + Generation

When a user asks something:

```text
User question
      ↓
Create query embedding
      ↓
Search for similar chunks
      ↓
Retrieve relevant content
      ↓
Add to model context
      ↓
LLM
      ↓
Answer
```

So the full picture is:

```text
             INDEXING
Documents ──→ Chunks ──→ Embeddings ──→ Vector DB
                                           │
                                           │
                                           ▼
QUERY ──→ Embedding ──→ Retrieval ──→ Relevant chunks
                                           │
                                           ▼
                                          LLM
                                           │
                                           ▼
                                         Answer
```

---

# Why Chunk Documents?

Suppose you have a 200-page PDF.

You probably don't want to retrieve the entire PDF for every question.

Instead, split it into smaller pieces:

```text
Document
 ├── Chunk 1
 ├── Chunk 2
 ├── Chunk 3
 ├── ...
 └── Chunk 500
```

Then retrieve only the useful chunks.

But chunking isn't simply:

```text
Every 500 characters → new chunk
```

Good chunking tries to preserve useful meaning.

For example, keeping:

```text
Heading
+
Paragraphs belonging to that heading
```

together is usually more useful than cutting the text randomly.

Chunking strategy becomes increasingly important as RAG systems get more complex.

---

# Embeddings

This is where `Embeddings.md` comes in.

Each chunk can be converted into a vector:

```text
"How do I deploy an application?"
             ↓
      Embedding model
             ↓
[0.12, -0.43, 0.81, ...]
```

The user's question is also converted into a vector.

Then the system searches for chunks whose vectors are similar to the query.

This allows **semantic search**.

For example:

```text
Query:
"How do I release my application?"

Document:
"Production deployment procedure..."
```

The wording isn't identical.

But the meanings are related.

---

# Vector Search

A simple retrieval process looks like:

```text
Query embedding
      ↓
Compare against document embeddings
      ↓
Rank by similarity
      ↓
Return top K chunks
```

For example:

```text
Query
 ↓
Similarity search

Chunk A → 0.91
Chunk B → 0.84
Chunk C → 0.79
Chunk D → 0.31

       ↓

Retrieve A, B, C
```

The similarity score depends on the retrieval method and embedding/search system.

Don't blindly interpret a score like `0.91` as "91% relevant."

---

# Keyword Search vs Semantic Search

RAG doesn't have to mean vector search.

### Keyword search

Looks for matching words.

```text
"deployment procedure"
```

May prioritize documents containing those exact terms.

### Semantic search

Looks for meaning.

```text
"How do I release an application?"
```

Can find:

```text
"Production deployment procedure"
```

even though the words differ.

### Hybrid search

Combines both.

```text
Keyword search
      +
Semantic search
      ↓
Better retrieval
```

For many real systems, hybrid retrieval can be more useful than relying on only one search method.

---

# Retrieval Is the Real Problem

A common misconception is:

> "RAG = put documents in a vector database."

Not really.

The difficult part is often:

> **Can the system retrieve the right information?**

Imagine the answer is in your knowledge base, but retrieval returns the wrong chunks.

The LLM may still confidently produce a bad answer.

So:

```text
Bad retrieval
     ↓
Bad context
     ↓
Bad answer
```

A powerful model cannot magically recover information that the retrieval system never gave it.

---

# Top-K Retrieval

A retrieval system often returns the top `K` results.

For example:

```text
K = 5
```

means:

```text
Query
 ↓
Retrieve 5 most relevant chunks
 ↓
LLM
```

But:

```text
More chunks ≠ better answer
```

Too few:

```text
Important information missing
```

Too many:

```text
Noise + larger context + higher cost
```

The right value depends on the task.

---

# Reranking

Initial retrieval may return several candidates.

A second model or algorithm can rerank them more carefully.

```text
Query
 ↓
Fast retrieval
 ↓
Top 50 candidates
 ↓
Reranker
 ↓
Best 5
 ↓
LLM
```

This is useful when simple similarity search isn't good enough.

A common architecture is therefore:

```text
Retrieve broadly
      ↓
Rerank precisely
      ↓
Generate
```

---

# Metadata Matters

Don't store only the text.

Useful metadata might include:

```text
document_id
title
department
author
created_at
updated_at
document_type
permissions
version
```

Then retrieval can include filters.

For example:

```text
Find documents about deployment
AND
department = Engineering
AND
environment = Production
```

This can dramatically improve retrieval quality.

It can also be critical for security.

---

# Access Control

This is one of the most important RAG security considerations.

Imagine:

```text
Employee A
```

is not allowed to access:

```text
Executive salary document
```

The RAG system must not retrieve that document for Employee A.

You cannot simply rely on the LLM to hide it afterward.

The access control should happen **before the content reaches the model**.

Conceptually:

```text
User
 ↓
Authentication
 ↓
Authorization / permission filtering
 ↓
Retrieval
 ↓
Relevant permitted documents
 ↓
LLM
```

RAG is therefore not just a search problem.

It's also an **access-control problem**.

---

# RAG Doesn't Train the Model

This distinction is important.

When you add a document to a RAG system:

```text
Document
 ↓
Embedding
 ↓
Vector database
```

you have **not retrained the LLM**.

The model's parameters haven't changed.

Instead, the information is supplied as context at inference time.

Compare:

### RAG

```text
Knowledge
 ↓
External storage
 ↓
Retrieved at runtime
 ↓
LLM context
```

### Fine-tuning

```text
Training examples
 ↓
Training
 ↓
Model parameters change
```

Use the right mechanism for the problem.

---

# RAG vs Fine-Tuning

A useful rule of thumb:

| Problem                                        | Usually consider     |
| ---------------------------------------------- | -------------------- |
| Model doesn't know private/current information | RAG                  |
| Need information from company documents        | RAG                  |
| Need citations/source documents                | RAG                  |
| Need a different response style                | Fine-tuning may help |
| Need specialized behavior                      | Fine-tuning may help |
| Need to update changing knowledge              | RAG                  |
| Need the model to perform a task consistently  | Fine-tuning may help |

And sometimes you use both.

```text
Fine-tuned model
      +
RAG
      ↓
Specialized behavior
+
External knowledge
```

---

# RAG Failure Modes

RAG does not automatically eliminate hallucinations.

It introduces its own failure points.

### Wrong chunk

The system retrieves irrelevant information.

### Missing chunk

The answer exists somewhere, but retrieval doesn't find it.

### Bad chunking

Important context was split apart.

### Stale data

The indexed document is outdated.

### Conflicting documents

Multiple sources disagree.

### Permission leak

The wrong user gets retrieved content.

### Context overload

Too much retrieved information confuses the model.

### Bad generation

The correct information was retrieved, but the model still produces an incorrect answer.

The pipeline therefore needs evaluation at multiple stages.

---

# "I Found It" ≠ "I Used It Correctly"

Suppose retrieval returns:

```text
Company policy:
Production deployments require approval from Team Lead.
```

The model answers:

```text
"Production deployments don't require approval."
```

Retrieval succeeded.

Generation failed.

This is why evaluating only the final answer isn't enough.

You should ask:

1. Did we retrieve the right information?
2. Did we provide it correctly?
3. Did the model use it correctly?
4. Did the final answer satisfy the user?

---

# RAG and Citations

For knowledge-heavy applications, returning sources is often valuable.

For example:

```text
Answer:
Production deployments require Team Lead approval.

Sources:
- Production Deployment Policy
- Release Management Guide
```

This lets users verify the answer.

It also makes the system more trustworthy.

But don't assume:

> "The answer has a citation, therefore it must be correct."

The citation itself needs to actually support the claim.

---

# Advanced RAG

Basic RAG:

```text
Query
 ↓
Vector search
 ↓
LLM
```

Real systems may evolve into:

```text
Query
 ↓
Query transformation
 ↓
Hybrid retrieval
 ↓
Metadata filtering
 ↓
Reranking
 ↓
Context construction
 ↓
LLM
 ↓
Citation / validation
```

Other techniques include:

* Query expansion
* Multiple retrieval strategies
* Parent/child chunks
* Document-aware retrieval
* Hybrid search
* Reranking
* Query routing
* Multi-step retrieval
* Graph-based retrieval

You don't need all of these to build a useful RAG system.

Start simple.

Measure.

Then add complexity only when the evaluation shows you need it.

---

# When to Use RAG

RAG is a strong candidate when:

* Information is private
* Information changes frequently
* You have a knowledge base
* Documents are too large to put directly into context
* You need source attribution
* You want to update knowledge without retraining the model

Typical examples:

```text
Company knowledge assistant
Documentation chatbot
Legal document search
Research assistant
Customer support
Internal policy assistant
Codebase knowledge assistant
```
---

# The Mental Model

RAG is essentially:

```text
Don't make the model memorize everything.

Store knowledge externally.

Find the relevant pieces.

Give those pieces to the model.

Let the model generate an answer from that context.
```

Or, even shorter:

> **Retrieve first. Generate second.**

---

# TL;DR

* RAG gives an LLM external knowledge at inference time.
* Documents are usually chunked and indexed.
* Embeddings enable semantic retrieval.
* Keyword, semantic, and hybrid search can all be used.
* Retrieval quality is often the biggest bottleneck.
* Reranking can improve candidate selection.
* Metadata and permissions matter.
* RAG does not retrain the model.
* RAG and fine-tuning solve different problems.
* RAG can still hallucinate.
* Evaluate retrieval **and** generation.
* Add complexity only when measurements justify it.

> **RAG isn't about giving an LLM more knowledge. It's about giving it the right knowledge at the right time.**
