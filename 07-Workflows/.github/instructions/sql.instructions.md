---
applyTo: "**/*.sql"
---

# SQL Instructions

- Use the existing database conventions.
- Prefer parameterized queries.
- Consider indexes and execution plans for performance-sensitive queries.
- Avoid SELECT * in production queries.
- Do not change schema without explicitly stating the migration impact.
- Preserve existing transaction behavior.