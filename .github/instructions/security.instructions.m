---
applyTo: "**/*.py"
---

## Security rules
- Never hardcode secrets.
- Never print secrets to console or logs.
- Mask passwords, bearer tokens, API keys, authorization headers, and connection strings before display.
- Treat all model outputs as untrusted.
- Validate command structure before execution.
- High-risk commands must require explicit confirmation.
- Be extra careful with commands containing sudo, rm, chmod, chown, kill, curl|bash, wget|bash, package installation, remote execution, or shell redirection.
- Prefer deny-by-default behavior when confidence is low.