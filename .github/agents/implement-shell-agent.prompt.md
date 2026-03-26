
# Copilot Agent Instructions

You are building a complete Python project.

## Goal

Create a Python-based console application that continuously reads user requests, uses an OpenAI agent-style call with model `gpt-5.4` to translate those requests into bash commands, shows the commands before execution, masks sensitive information in displayed commands and outputs, supports loading environment variables from a `.env` file, and then executes the commands safely.

---

## Required behavior

### 1. Interactive loop
Build a console app that:

- runs in a loop
- periodically prompts the user for input from stdin
- exits when the user types `exit` or `quit`

Prompt example:

```text
Enter request (or 'exit' to quit):
````

---

### 2. OpenAI agent-style command generation

The application must:

* use model `gpt-5.4`
* use an agent-style API flow, not a completion-style call
* interpret the user request as bash commands
* return structured output, not free-form text

Expected structured output shape:

```json
{
  "summary": "Short explanation of what will be done",
  "commands": [
    "pwd",
    "ls -la"
  ],
  "warnings": [
    "This may modify files"
  ]
}
```

Requirements:

* commands must be minimal and relevant
* commands must be valid for bash on Linux
* risky or destructive operations must be clearly marked in `warnings`
* the result must be machine-readable JSON or equivalent typed structure

---

### 3. Preview before execution

Before running any command, the application must print:

* the summary
* the warnings
* the commands to be executed

All displayed commands must pass through a masking/redaction layer before being printed.

---

### 4. Command execution

The application must:

* execute generated bash commands sequentially
* capture stdout, stderr, and exit code
* print execution results to the console
* mask sensitive data in printed output
* continue the loop after execution unless the user exits

---

### 5. Sensitive data masking

Implement redaction for secrets appearing in:

* commands
* environment-derived values
* stdout
* stderr
* logs
* exceptions printed to the console

Mask at least the following patterns:

* `password=...`
* `passwd=...`
* `token=...`
* `api_key=...`
* `secret=...`
* `Authorization: Bearer ...`
* `Bearer ...`
* `OPENAI_API_KEY=...`

Examples of required output behavior:

* `password=abc123` → `password=***`
* `Authorization: Bearer eyJabc...` → `Authorization: Bearer ***`
* `OPENAI_API_KEY=sk-abc...` → `OPENAI_API_KEY=***`

Preserve surrounding structure and redact only the sensitive value.

---

### 6. .env support

Use `.env` support via `python-dotenv`.

Requirements:

* load environment variables from `.env`
* validate configuration at startup
* support at least:

  * `OPENAI_API_KEY`
  * `OPENAI_MODEL` with default `gpt-5.4`
* provide `.env.example`

---

### 7. Safety layer

Implement a basic safety guard before execution.

Requirements:

* include a denylist for obviously destructive commands
* block dangerous patterns by default
* make the safety layer easy to extend

Examples to deny by default:

* `rm -rf /`
* `mkfs`
* `dd if=... of=/dev/...`
* fork bombs
* direct destructive writes to block devices

If a command is blocked, explain why and do not execute it.

---

## Technical requirements

### Language and runtime

* Python 3.11+
* runnable from CLI
* clean modular structure
* production-style code, not a toy snippet

### Project structure

Create a project similar to:

```text
project-root/
  app.py
  agent_runner.py
  bash_executor.py
  masking.py
  config.py
  safety.py
  models.py
  prompts/
    system_prompt.md
  requirements.txt
  .env.example
  README.md
```

You may improve the structure slightly if it helps readability.

---

## Architecture requirements

### app.py

Responsible mainly for orchestration:

* startup
* config load
* interactive loop
* calling the agent layer
* previewing commands
* invoking execution
* printing results

### agent_runner.py

Responsible for:

* OpenAI integration
* agent-style request flow
* prompting
* parsing structured output
* returning typed results

### bash_executor.py

Responsible for:

* subprocess execution
* capturing stdout/stderr/return code
* sequential execution
* returning normalized execution results

### masking.py

Responsible for:

* masking secrets in commands
* masking secrets in stdout/stderr
* masking secrets in logs and displayed errors

### config.py

Responsible for:

* loading `.env`
* validating required settings
* exposing typed configuration

### safety.py

Responsible for:

* denylist checks
* command safety inspection
* producing human-readable block reasons

### models.py

Responsible for typed models such as:

* agent response
* execution result
* app config

---

## OpenAI integration requirements

Use the modern OpenAI Python SDK.

The implementation must clearly reflect an **agent-oriented flow** rather than a legacy completion pattern.

Requirements:

* isolate model interaction in its own module
* use structured output where practical
* validate the returned data
* do not return raw unvalidated free text to the executor

If needed, create a wrapper that:

* sends a system prompt
* sends the user request
* requests structured output
* validates `summary`, `commands`, and `warnings`

---

## Prompting requirements

Create `prompts/system_prompt.md`.

The system prompt must instruct the model to:

* translate user intent into bash commands
* prefer safe, minimal, and direct commands
* avoid destructive operations unless explicitly requested
* surface warnings for risky actions
* return only structured output
* avoid explanations outside the schema

---

## Logging requirements

Add logging for:

* app startup
* config loaded
* request received
* commands generated
* safety checks
* execution started
* execution finished
* errors

Important:

* never log secrets in plaintext
* always mask sensitive values before logging

---

## Code quality requirements

* use type hints
* use docstrings for important functions/classes
* keep modules small and focused
* include basic error handling
* avoid huge monolithic functions
* keep business logic testable

---

## Deliverables

Generate all files needed for a runnable project:

1. Complete Python source files
2. `requirements.txt`
3. `.env.example`
4. `README.md`
5. `prompts/system_prompt.md`

---

## README requirements

The README must include:

* what the project does
* setup instructions
* Python version requirement
* how to create `.env`
* how to install dependencies
* how to run the app
* example usage
* security warning explaining that AI-generated shell commands are executed

---

## Example behavior

### Input

```text
List all Python files in the current directory and count them
```

### Structured agent result

```json
{
  "summary": "List Python files in the current directory and count them.",
  "commands": [
    "find . -maxdepth 1 -type f -name '*.py'",
    "find . -maxdepth 1 -type f -name '*.py' | wc -l"
  ],
  "warnings": []
}
```

### Expected console flow

* print masked summary/warnings/commands
* run commands
* print masked stdout/stderr
* wait for next request

---

## Important constraints

* do not leave placeholders such as TODO
* do not implement only fragments
* do not use legacy completion-style patterns
* do not expose secrets in output or logs
* do not skip the safety layer
* do not skip `.env` support
* produce a complete working project

---

## Build instructions

Now generate the full project with all files and complete code.

````

You can also add this companion file for stronger agent behavior:

`/prompts/system_prompt.md`

```md
You are an AI system that converts user requests into safe bash commands for Linux.

Your job:
- understand the user intent
- produce the minimal correct bash commands
- prefer safe commands
- avoid destructive actions unless clearly requested
- include warnings for risky actions
- return structured output only

Return output in this shape:

{
  "summary": "Short explanation",
  "commands": ["command1", "command2"],
  "warnings": ["warning1"]
}

Rules:
- output only valid JSON
- do not include markdown fences
- do not include commentary outside the JSON structure
- keep commands concise and executable in bash
- prefer read-only operations unless modification is explicitly requested
- if a request appears dangerous, still describe the likely commands but include strong warnings
- do not include secrets
````

And this minimal `.env.example`:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-5.4
LOG_LEVEL=INFO
```

If you want, I can turn this into a **full ready project scaffold** in English with all Python files already written.
