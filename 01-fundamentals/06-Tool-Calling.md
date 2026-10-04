# Tool Calling

An LLM can generate text.

But text alone can't:

* Query your database
* Check today's weather
* Send an email
* Create a GitHub issue
* Read a file
* Execute code
* Book something
* Call an internal API

**Tool calling gives the model a way to interact with external systems.**

---

## The Basic Idea

Instead of:

```text
User
 ↓
LLM
 ↓
Text response
```

we can have:

```text
User
 ↓
LLM
 ↓
Tool call
 ↓
External system
 ↓
Tool result
 ↓
LLM
 ↓
Final response
```

For example:

```text
User:
"What is the current price of BTC?"

        ↓

LLM:
"I need the current market price."

        ↓

Price API

        ↓

"$112,430"

        ↓

LLM:
"Bitcoin is currently $112,430."
```

The important part:

> **The model does not magically know the current price. It requests the tool that does.**

---

# What Is a Tool?

A tool is simply an operation the AI application makes available to the model.

For example:

```text
get_weather(city)
search_database(query)
send_email(to, subject, body)
create_ticket(title, description)
calculate(expression)
```

Each tool should have a clearly defined interface.

For example:

```text
get_weather(
    city: string
)
```

or:

```text
create_ticket(
    title: string,
    description: string,
    priority: string
)
```

The model needs to know:

* Tool name
* What it does
* Parameters
* Parameter types
* Sometimes allowed values / constraints

---

# The Model Doesn't Execute the Tool

This distinction is important.

The LLM typically **requests** a tool call.

The surrounding application actually executes it.

Conceptually:

```text
              ┌──────────────┐
              │     LLM      │
              └──────┬───────┘
                     │
              "call get_weather"
                     │
                     ▼
              ┌──────────────┐
              │ AI Application│
              └──────┬───────┘
                     │
                     ▼
              ┌──────────────┐
              │ Weather API  │
              └──────┬───────┘
                     │
                     ▼
                Tool result
                     │
                     ▼
                    LLM
```

This gives the application control over what the model is actually allowed to do.

---

# Why Structured Tool Calls Matter

Imagine asking an LLM:

```text
Please tell my application to create a ticket
called "Login broken" with high priority.
```

Parsing arbitrary natural language is fragile.

Instead, the model can produce something conceptually like:

```json
{
  "tool": "create_ticket",
  "arguments": {
    "title": "Login broken",
    "priority": "high"
  }
}
```

Now the application knows exactly what the model wants.

The application can:

1. Validate the request
2. Check permissions
3. Execute the tool
4. Return the result

---

# Tool Calling Loop

A real AI application often works like this:

```text
User request
     ↓
     LLM
     ↓
Does it need a tool?
   ↙       ↘
 No         Yes
 ↓           ↓
Answer    Tool call
             ↓
        Validate request
             ↓
        Execute tool
             ↓
        Tool result
             ↓
             LLM
             ↓
          Answer
```

There may be multiple calls:

```text
User
 ↓
LLM
 ↓
search_customer()
 ↓
LLM
 ↓
get_orders()
 ↓
LLM
 ↓
calculate_total()
 ↓
LLM
 ↓
Answer
```

This is one of the building blocks behind AI agents.

---

# Tool Calling ≠ Agents

A tool call by itself does **not** make something an agent.

For example:

```text
User: "What's the weather?"
       ↓
LLM → get_weather()
       ↓
Answer
```

That's just tool calling.

An agent generally involves a loop where the system can:

* Decide what to do
* Choose tools
* Observe results
* Continue
* Potentially change its approach
* Stop when the task is complete

Conceptually:

```text
Goal
 ↓
Reason / decide
 ↓
Tool
 ↓
Observe
 ↓
Decide again
 ↓
Tool
 ↓
...
 ↓
Done
```

We'll go much deeper into this in `06-agents/`.

---

# Tools Can Be Read or Write

This distinction is extremely important.

### Read tools

They retrieve information.

```text
get_customer()
search_documents()
get_stock_price()
query_database()
```

### Write tools

They change something.

```text
send_email()
delete_file()
create_ticket()
transfer_money()
deploy_application()
```

Write operations are inherently riskier.

An AI system that can **read** your database is one thing.

An AI system that can **modify** your database is another.

---

# Permissions Matter

Never assume:

> "If the model can call the tool, it should be allowed to do anything the tool can do."

Tools should have appropriate permissions.

For example, instead of:

```text
execute_sql(any_query)
```

prefer narrower capabilities where possible:

```text
get_customer_orders(customer_id)
```

The second exposes a much smaller attack surface.

This principle is sometimes called **least privilege**:

> Give the AI only the permissions it actually needs.

---

# Human Approval

For risky operations, introduce a human checkpoint.

For example:

```text
LLM
 ↓
create_refund()
 ↓
Human approval
 ↓
Execute
```

Potential approval points include:

* Sending external messages
* Deleting data
* Financial transactions
* Production deployments
* Changing permissions
* Creating accounts
* Publishing content

Not every tool needs human approval.

But high-impact actions should not blindly execute just because an LLM requested them.

---

# Tool Results Become Context

When a tool returns information, that result is normally fed back to the model.

Example:

```text
User:
"How many open incidents do we have?"

LLM
 ↓
query_incidents()
 ↓
{
  "open": 17,
  "critical": 2
}
 ↓
LLM
 ↓
"You currently have 17 open incidents,
including 2 critical incidents."
```

The tool result becomes part of the model's context.

This connects directly to `tokens-and-context.md`.

---

# Tool Errors

Tools can fail.

For example:

```text
LLM
 ↓
get_customer()
 ↓
Database unavailable
```

A robust application should not simply crash.

It can return a structured error:

```json
{
  "success": false,
  "error": "Database unavailable"
}
```

The model can then decide how to respond or whether another approach is possible.

But don't let the model endlessly retry.

Set boundaries such as:

* Maximum tool calls
* Timeouts
* Retry limits
* Rate limits
* Cost limits

---

# Tool Calling vs RAG

They solve different problems.

### RAG

Used when the model needs relevant information from a knowledge base.

```text
Question
 ↓
Retrieve documents
 ↓
LLM
 ↓
Answer
```

### Tool calling

Used when the model needs to interact with an external system.

```text
Question
 ↓
LLM
 ↓
Call API / DB / service
 ↓
Result
 ↓
LLM
```

Sometimes you use both:

```text
User
 ↓
LLM
 ├── RAG → company documentation
 │
 └── Tool → live ticket system
 ↓
Answer
```

---

# Tool Calling vs MCP

Tool calling is the **capability**.

MCP is a **standardized way of exposing capabilities to AI systems**.

Without a standard:

```text
AI App
 ├── custom GitHub integration
 ├── custom database integration
 ├── custom Slack integration
 └── custom filesystem integration
```

With MCP:

```text
AI Client
    ↓
   MCP
    ↓
 ┌───────┬────────┬──────────┐
 GitHub  Database  Filesystem
```

MCP doesn't replace tool calling.

It provides a standardized protocol for connecting AI applications to tools and other capabilities.

We'll build this properly in `04-mcp/`.

---

# Good Tool Design

Prefer tools that are:

### Narrow

```text
get_invoice(invoice_id)
```

over:

```text
do_anything_in_database(query)
```

### Explicit

Tool names and parameters should clearly describe their purpose.

### Validated

Validate every argument before execution.

### Permission-aware

The tool should operate with the minimum required permissions.

### Observable

Log important tool calls, failures, and outcomes.

### Idempotent where possible

If a request gets retried, it shouldn't accidentally perform the same dangerous action twice.

---

# Example: Internal Support Assistant

Imagine an AI assistant for an engineering team.

Available tools:

```text
search_docs()
search_incidents()
get_incident()
create_incident()
get_deployment_status()
```

User:

```text
"Why did the payments service fail last night?"
```

The model might:

```text
search_docs()
      ↓
search_incidents()
      ↓
get_incident()
      ↓
get_deployment_status()
      ↓
Answer
```

---

# When to Use Tool Calling

Use tools when the AI needs:

* Current information
* Private information
* Calculations
* Database access
* External APIs
* File access
* Business systems
* Actions in another application

---

# When Not to Use It

Don't create a tool just because you can.

If the model can answer reliably from the provided context, a tool may be unnecessary.

And if a deterministic program can perform the task more reliably without an LLM making the decision, use the program.

---

# The Mental Model

Remember these three layers:

```text
LLM
"Decide what information/action is needed"

        ↓

Tool
"Provide the capability"

        ↓

Application
"Control, validate and execute it"
```

Or even shorter:

> **The model decides. The application enforces. The tool does.**

That's the foundation for MCP, RAG systems, workflows, and agents.

---

# TL;DR

* LLMs generate text; tools give them capabilities.
* The model usually requests a tool call rather than executing it directly.
* Tool calls should be structured and validated.
* Tool results become context for the model.
* Read operations are generally safer than write operations.
* Use least privilege.
* High-impact actions may require human approval.
* Tools can fail, so handle errors and retries.
* Tool calling is not the same thing as an agent.
* RAG provides knowledge; tools provide capabilities.
* MCP standardizes how AI systems can connect to capabilities.
* Never treat the model itself as a security boundary.

> **An LLM becomes much more useful when it can interact with the world—but the more power you give it, the more important your application's boundaries become.**
