from src.models import RiskLevel
from src.risk import classify_command_risk


def test_read_only_command_is_low_risk() -> None:
    assert classify_command_risk("ls -la") == RiskLevel.LOW


def test_compound_command_with_rm_is_high_risk() -> None:
    command = "echo ok && rm -rf /tmp/demo"

    assert classify_command_risk(command) == RiskLevel.HIGH


def test_redirect_only_command_is_medium_risk() -> None:
    command = "echo hello > out.txt"

    assert classify_command_risk(command) == RiskLevel.MEDIUM
