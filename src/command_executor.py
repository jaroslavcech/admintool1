from __future__ import annotations

import subprocess

from .models import CommandExecutionResult


class CommandExecutor:
    def __init__(self, timeout_seconds: int) -> None:
        self.timeout_seconds = timeout_seconds

    def execute(self, command: str) -> CommandExecutionResult:
        try:
            completed = subprocess.run(
                command,
                shell=True,
                executable="/bin/bash",
                text=True,
                capture_output=True,
                timeout=self.timeout_seconds,
                check=False,
            )
            return CommandExecutionResult(
                command=command,
                stdout=completed.stdout,
                stderr=completed.stderr,
                exit_code=completed.returncode,
            )
        except subprocess.TimeoutExpired as exc:
            return CommandExecutionResult(
                command=command,
                stdout=exc.stdout or "",
                stderr=(exc.stderr or "") + f"\nCommand timed out after {self.timeout_seconds}s",
                exit_code=124,
                timed_out=True,
                error_message="Command execution timed out.",
            )
        except Exception as exc:
            return CommandExecutionResult(
                command=command,
                stdout="",
                stderr=str(exc),
                exit_code=1,
                timed_out=False,
                error_message="Command execution failed unexpectedly.",
            )
