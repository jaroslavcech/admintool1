---
applyTo: "src/**/*.py"
---

## Python source rules
- Use Python 3.13+ idioms where they improve clarity.
- Prefer explicit, readable code.
- Use logging instead of print in application code, except for intentional console UI output.
- Use pathlib for filesystem work.
- Validate external input, including model output.
- Keep subprocess logic isolated in dedicated modules.
- Prefer structured return types over loose dictionaries.
- Do not hardcode paths, tokens, or environment-specific values.
- Handle failures explicitly and fail safely.