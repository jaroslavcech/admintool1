# Copilot instructions for this repository

You are working on a Python 3.13+ project that builds a console-based system for converting natural language requests into bash commands using the OpenAI Agents approach.

## High-level goals
- Build production-like, maintainable code.
- Prefer clarity over cleverness.
- Keep security in mind at all times.
- Treat model output as untrusted until validated.
- Never hardcode secrets.
- Prefer small, testable modules over large scripts.

## Project behavior
The application should:
- run in a console loop
- read user prompts from stdin
- interpret requests as bash commands through an OpenAI agent
- print commands before execution
- mask sensitive values in printed output
- classify command risk
- require explicit confirmation for dangerous commands
- execute commands with timeout and proper error handling
- support configuration via `.env`

## OpenAI usage rules
- Use model `gpt-5.4`
- Use an agent-style workflow, not legacy completion/chat-completion patterns
- Prefer structured outputs validated in Python
- Do not rely on free-form model text for execution logic
- If the output is malformed, fail safely

## Code quality
- Use type hints.
- Add docstrings for public functions and classes.
- Prefer dataclasses or Pydantic models for structured data.
- Prefer pathlib over os.path when practical.
- Avoid unnecessary abstractions.
- Keep functions short and focused.
- Reuse existing patterns in the repository.

## Security
- Never expose tokens, passwords, API keys, bearer values, authorization headers, or connection strings in console output.
- All displayed commands must go through a masking/redaction layer first.
- Be conservative with subprocess execution.
- Flag risky commands clearly.
- Do not auto-run high-risk commands.

## Testing
- Add tests for all non-trivial logic.
- Prefer pytest.
- Cover both happy-path and failure-path behavior.
- Include tests for masking, risk classification, and agent-output validation.

## Output style
When generating code:
- prefer complete working code over pseudocode
- explain changes briefly
- do not introduce parallel architectures without a good reason
- keep changes minimal but effective