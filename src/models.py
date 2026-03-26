from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class AgentCommandProposal(BaseModel):
    bash_command: str | list[str] | None = Field(
        default=None,
        description="A single bash command, list of commands, or None when shell is unsuitable.",
    )
    explanation: str = Field(default="")
    risk_level: RiskLevel = Field(default=RiskLevel.LOW)
    requires_confirmation: bool = Field(default=False)

    def commands(self) -> list[str]:
        if self.bash_command is None:
            return []
        if isinstance(self.bash_command, str):
            return [self.bash_command.strip()] if self.bash_command.strip() else []
        return [c.strip() for c in self.bash_command if c and c.strip()]


class CommandExecutionResult(BaseModel):
    command: str
    stdout: str
    stderr: str
    exit_code: int
    timed_out: bool = False
    error_message: str | None = None
