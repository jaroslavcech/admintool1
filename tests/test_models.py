import pytest
from pydantic import ValidationError

from src.models import AgentCommandProposal, RiskLevel


def test_agent_command_proposal_normalizes_command_list() -> None:
    proposal = AgentCommandProposal(
        bash_command=[" ls ", "", "pwd"],
        explanation="ok",
        risk_level=RiskLevel.LOW,
        requires_confirmation=False,
    )

    assert proposal.commands() == ["ls", "pwd"]


def test_agent_command_proposal_rejects_invalid_risk_level() -> None:
    with pytest.raises(ValidationError):
        AgentCommandProposal(
            bash_command="ls",
            explanation="bad",
            risk_level="critical",
            requires_confirmation=False,
        )
