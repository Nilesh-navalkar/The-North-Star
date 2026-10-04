# Global Prompts

A Markdown file does not automatically become an AI instruction.

This:

```text
analysis.md
```

is just a file.

The AI client needs to know:

```text
What file?
When should it be loaded?
For which task?
```

Different AI tools solve this differently.

This lab uses VS Code + GitHub Copilot to demonstrate the underlying idea.

---

# 1. Three Different Things

There are three concepts to understand.

## Custom instructions

Persistent instructions automatically applied within a defined scope.

Example:

```text
.github/copilot-instructions.md
```

This can define repository-wide behavior.

VS Code/Copilot automatically adds it to applicable requests.

---

## Path-specific instructions

Instructions that only apply when working with matching files.

Example:

```text
.github/instructions/csharp.instructions.md
```

with:

```yaml
---
applyTo: "**/*.cs"
---
```

Now the instructions can apply when Copilot is working with C# files.

You don't need to manually paste the instructions into every request.

---

## Prompt files

Reusable prompts that you intentionally invoke for a task. (type /promptName in Agent chat to invoke along side your prompt)

Example:

```text
.github/prompts/review.prompt.md
```

This is different from an always-on instruction.

Think:

```text
Instructions
    ↓
"What rules should AI generally follow?"

Prompt
    ↓
"What do I want AI to do right now?"
```
---

** if prompts do not show up in agent chat :
 1. open cmd pallet (ctrl+shift+p)
 2. open Preferences: Open Workspace Settings (JSON)
 3. Paste the following and save : 
    {
        "chat.promptFiles": true
    }
 4. Make sure .github folder is in the root of repo and prompts/instructions are named correctly   

---
