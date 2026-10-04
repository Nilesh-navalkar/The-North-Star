# Secrets

AI projects quickly accumulate credentials:

```text
API keys
database credentials
GitHub tokens
MCP credentials
cloud credentials
```

Keep them out of:

```text
source code
Git history
logs
AI prompts
screenshots
```

---

## 1. Never Hard-Code Credentials

Don't:

```python
API_KEY = "sk-..."
```

Don't:

```json
{
  "apiKey": "sk-..."
}
```

Don't commit:

```text
.env
credentials.json
private-key.pem
```

---

## 2. Use Environment Variables

Local development:

```text
API_KEY=<value>
```

Application:

```python
import os

api_key = os.environ["API_KEY"]
```

---
