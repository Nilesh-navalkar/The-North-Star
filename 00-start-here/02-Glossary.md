# Glossary

A quick reference for common AI terms.

This is intentionally concise. If a term needs a deeper explanation, follow the link to the relevant section.

---

## A

### Agent

An AI system that can observe information, decide what to do, use tools, and repeat the process to accomplish a goal.

**Mental model:**

```text
Observe → Reason → Act → Observe → ...
```

→ `06-agents/`

### Agentic

Describes a system or workflow that gives a model some autonomy to decide next steps, rather than following only a fixed sequence.

More autonomy ≠ automatically better.

### AI — Artificial Intelligence

The broad field of building systems that perform tasks associated with human intelligence.

### AI Application

The complete software system built around a model: prompts, context, data, tools, logic, security, UX, evaluation, and humans.

```text
AI Application
├── Model
├── Prompts
├── Context
├── Data
├── Tools
├── Logic
├── Security
└── Humans
```

### Alignment

The problem of making AI systems behave in ways that match human intent, values, and safety requirements.

### API — Application Programming Interface

A defined way for software to communicate with another system. Most hosted AI models are accessed through APIs.

### Attention

A neural-network mechanism that lets a model weigh which parts of the input matter most when producing an output. Central to transformers.

### Autonomy

The degree to which an AI system can decide and act without human approval. Usually a tradeoff with control and predictability.

---

## B

### Benchmark

A standard test or dataset used to compare model or system performance.

### Bias

Systematic error or unfairness in data, models, or outputs. Bias can lead to skewed or harmful behavior.

---

## C

### Chain-of-Thought (CoT)

A reasoning technique where a model works through intermediate steps before giving a final answer. Can improve some tasks, but is not a guarantee of correctness.

### Chunking

Splitting documents into smaller pieces so they can be embedded, retrieved, and used as context.

→ `05-rag/`

### Closed-weight

A model whose weights are not publicly released. You typically access it through an API or hosted service.

### Context

The information provided to a model when generating a response.

This can include instructions, conversation history, documents, tool results, code, images, etc.

**Context ≠ memory.**

→ `01-fundamentals/02-tokens-and-context.md`

### Context Window

The maximum amount of context a model can process in a single interaction.

Usually measured in tokens.

### Copilot

An AI assistant embedded into a tool or workflow to help a human perform tasks, often with the human still in control.

---

## D

### Data

Raw information used to train, evaluate, or ground an AI system. Data quality strongly affects system quality.

### Dataset

An organized collection of data used for training, evaluation, or testing.

### Deep Learning

A subset of machine learning based primarily on neural networks with multiple layers.

Modern LLMs and many computer-vision systems use deep learning.

### Diffusion Model

A generative model that creates data—often images—by learning to reverse a gradual noising process.

---

## E

### Embedding

A numerical representation of data that captures semantic relationships.

Text with similar meaning tends to have similar embeddings.

Commonly used for:

* Semantic search
* RAG
* Recommendations
* Clustering

→ `01-fundamentals/04-embeddings.md`

### Epoch

One full pass through a training dataset during model training.

### Evaluation

The process of measuring whether an AI system actually works well.

Examples:

* Accuracy
* Relevance
* Groundedness
* Latency
* Cost
* Safety

"If it feels good" is not an evaluation strategy.

→ `01-fundamentals/09-evaluation.md`

---

## F

### Feature

An input property or characteristic used by a model. Deep learning often learns features automatically instead of requiring humans to define them.

### Few-shot

A prompting approach that gives a model a small number of examples of the desired task.

### Fine-tuning

Training an existing model further on a specific dataset to change or improve its behavior for a particular task.

Useful when you need the model to **behave differently**, not simply know additional information.

→ `01-fundamentals/08-fine-tuning.md`

### Foundation Model

A large, general-purpose model trained on broad datasets that can be adapted to many tasks.

LLMs are one type of foundation model.

### Function Calling

A capability that lets a model request a specific function or tool with structured arguments. Often used interchangeably with tool calling.

→ See **Tool Calling**.

---

## G

### Generative AI

AI capable of generating new content such as text, code, images, audio or video.

### Grounding

Tying model output to specific evidence, sources, retrieved context, or tool results.

Grounding helps reduce hallucination.

### Guardrails

Constraints, validation, filters, or policies around inputs and outputs to keep an AI system safe, reliable, and within scope.

---

## H

### Hallucination

When an AI model produces information that appears plausible but is incorrect, fabricated or unsupported.

Treat model output as output—not truth.

### Hybrid Search

A retrieval approach that combines keyword search and semantic/vector search, often to improve recall and relevance.

→ `05-rag/`

---

## I

### Inference

Running a trained model to produce an output.

```text
Input → Trained Model → Output
```

Training creates or updates the model.

Inference uses it.

---

## J

### Jailbreak

An input designed to bypass a model's safety rules or system instructions. Related to prompt injection, but usually focused on policy evasion.

---

## K

### Knowledge Cutoff

The date after which a model has no training data. Models may not know about events after their cutoff unless given updated context or tools.

---

## L

### Latency

The time it takes for a system to respond. Important for user experience, agents, and real-time applications.

### LLM — Large Language Model

A model trained to work with language at large scale.

Modern LLMs can generate text, analyze information, write code, use tools and perform many other tasks.

→ `01-fundamentals/01-llms.md`

### Local Model

A model running on your own hardware rather than through a hosted API. Useful for privacy, cost control, and offline use.

### LoRA — Low-Rank Adaptation

A parameter-efficient technique for fine-tuning models.

Instead of modifying the entire model, LoRA trains a much smaller set of additional parameters.

→ `01-fundamentals/08-fine-tuning.md`

---

## M

### Machine Learning

A branch of AI where systems learn patterns from data rather than relying entirely on explicitly programmed rules.

### MCP — Model Context Protocol

An open protocol for connecting AI applications to external tools, resources and data.

Think:

> USB-C for AI integrations.

→ `04-mcp/`

### Memory

Information deliberately persisted across interactions so a system can recall it later.

**Memory ≠ context.** Context is what is available right now; memory is what you choose to store for later.

### Model

The learned mathematical structure—usually parameters or weights—that maps inputs to outputs.

A model is one component of an AI application, not the whole application.

### Moderation

The process of detecting and filtering harmful, unsafe, or policy-violating content in inputs or outputs.

### Multimodal AI

AI that can work with multiple types of information, such as text, images, audio and video.

---

## N

### Neural Network

A layered mathematical function, loosely inspired by neurons, that learns patterns from data.

Deep learning uses neural networks with many layers.

### NLP — Natural Language Processing

The field of AI focused on understanding and generating human language.

---

## O

### Open-weight

A model whose weights are publicly released, often allowing local use, modification, or self-hosting.

### Overfitting

When a model learns training data too specifically—including noise—and performs poorly on new data.

---

## P

### Parameter

A value inside a model that is learned during training. Large models can have billions of parameters.

### PII — Personally Identifiable Information

Data that can identify a specific person. Handling PII safely is a core requirement in many AI systems.

### Precision

In evaluation, the fraction of retrieved or predicted items that are relevant/correct.

### Prompt

Input given to an AI model to request a particular response or behavior.

A prompt can contain instructions, context, examples and data.

### Prompt Engineering

The practice of designing prompts to reliably get useful model behavior.

### Prompt Injection

An attack where untrusted input attempts to manipulate an AI system's instructions or behavior.

For example, a document being processed by an AI system could contain instructions intended to override the system's actual task.

Prompt injection is a security problem, not simply a "bad prompt."

---

## Q

### Quantization

Reducing the numerical precision of a model's parameters to save memory and compute, often with some tradeoff in quality.

---

## R

### RAG — Retrieval-Augmented Generation

A pattern where relevant external information is retrieved and provided to a model as context before generating an answer.

```text
Question
   ↓
Retrieve relevant information
   ↓
Add to context
   ↓
LLM
   ↓
Answer
```

Useful when answers need to be grounded in changing or private information.

→ `05-rag/`

### Recall

In evaluation, the fraction of relevant items that were successfully retrieved or identified.

### Red Teaming

Adversarial testing of an AI system to find failures, unsafe behavior, prompt injections, jailbreaks, and other weaknesses.

### Reinforcement Learning

A training approach where an agent learns by taking actions and receiving rewards or penalties.

### Reranking

A second-stage retrieval process that reorders initially retrieved results to identify the most relevant ones.

Commonly used in RAG systems.

### Reward Model

A model trained to score outputs according to human preferences or desired behavior, often used in RLHF.

### RLHF — Reinforcement Learning from Human Feedback

A technique for aligning models with human preferences by training them using human feedback as a reward signal.

---

## S

### Safety

The broad effort to ensure AI systems do not cause harm, behave within policy, and remain robust against misuse.

### Semantic Search

Search based on meaning rather than exact keywords, usually using embeddings.

→ See also **Vector Search**, **Embedding**.

### Self-attention

The attention mechanism a transformer uses to relate different positions in the same input sequence.

### Structured Output

Model output constrained to a predictable structure, commonly JSON or a defined schema.

Useful when AI output is going into software rather than directly to a human.

### Supervised Learning

Training with labeled examples, where the model learns to map inputs to known correct outputs.

### System Prompt

High-level instructions that set a model's role, rules, constraints, and behavior before user input.

---

## T

### Temperature

A sampling setting that controls how random or deterministic model output is. Lower is usually more predictable; higher is more varied.

### Token

A unit of text processed by a language model.

A token might represent:

* Part of a word
* A whole word
* Punctuation
* Whitespace
* Other pieces of text

Tokens affect context limits, latency and cost.

→ `01-fundamentals/02-tokens-and-context.md`

### Tool Calling

A capability that allows a model to request that an external tool or function be executed.

```text
User
 ↓
LLM
 ↓
"I need to call this tool"
 ↓
Deterministic Application executes tool
 ↓
Result → LLM
 ↓
Response
```

Tool calling is one of the foundations of agents and AI workflows.

### Training

The process of adjusting a model's parameters using data so it can perform a task.

Training creates or updates the model. Inference uses it.

### Transfer Learning

Using knowledge from one task or model to improve learning on another task.

### Transformer

The neural-network architecture based on attention that underpins most modern LLMs.

---

## U

### Underfitting

When a model is too simple or undertrained to capture the underlying patterns in the data.

### Unsupervised Learning

Training without labeled outputs, often to discover structure, clusters, or representations in data.

---

## V

### Vector Database

A database optimized for storing and searching vector representations such as embeddings.

Commonly used in semantic search and RAG.

→ `05-rag/vector-databases.md`

### Vector Search

Search by comparing vector representations, usually embeddings. Often used for semantic search.

→ See **Semantic Search**.

---

## W

### Weights

The learned parameters of a neural network. "Open-weight" means the weights are available.

### Workflow

A predefined sequence of actions used to accomplish a task.

AI can be inserted into specific decision points without making the entire workflow autonomous.

```text
Trigger → Action → AI → Approval → Action
```

→ `07-workflows/`

---

## Z

### Zero-shot

A prompting approach where a model is asked to perform a task without examples.

---

# The Important Distinctions

### RAG vs Fine-tuning

**RAG:** Give the model information.

**Fine-tuning:** Change the model's behavior.

Don't fine-tune a model just because you have a pile of documents.

---

### Workflow vs Agent

**Workflow:** You define the process.

**Agent:** The model has more freedom to decide the next action.

More autonomy ≠ automatically better.

---

### Context vs Memory

**Context:** Information available right now.

**Memory:** Information deliberately persisted for future interactions.

---

### Model vs AI Application

**Model:** The underlying intelligence.

**Application:** Everything built around it.

```text
AI Application
├── Model
├── Prompts
├── Context
├── Data
├── Tools
├── Logic
├── Security
└── Humans
```

The model is only one piece of the system.

---

### Training vs Inference

**Training:** The model learns.

**Inference:** The model is used.

---

### Prompt vs System Prompt

**Prompt:** The request or input for a specific interaction.

**System Prompt:** The higher-level rules and role that shape how the model should behave across interactions.

---

### Semantic Search vs Keyword Search

**Semantic Search:** Matches meaning using embeddings.

**Keyword Search:** Matches exact words or terms.

**Hybrid Search:** Combines both.

---

### Open-weight vs Closed-weight

**Open-weight:** Weights are available; you can often self-host.

**Closed-weight:** Weights are not released; you usually use an API.

---

### Fine-tuning vs LoRA

**Fine-tuning:** Can update the whole model.

**LoRA:** Updates a small set of additional parameters; more efficient.

---

### Hallucination vs Grounding

**Hallucination:** Unsupported or fabricated output.

**Grounding:** Tying output to evidence, sources, or retrieved context.

---

# Keep This Page Alive

This glossary should grow as AI Forward grows.

When introducing a new important concept:

1. Add a short definition here.
2. Link to the deeper explanation.
3. Don't turn the glossary entry into the deeper explanation.

The glossary answers:

> **"What does this mean?"**

The other sections answer:

> **"How does this actually work?"**