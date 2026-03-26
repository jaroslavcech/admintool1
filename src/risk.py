from __future__ import annotations

import shlex

from .models import RiskLevel


RISK_ORDER = {
    RiskLevel.LOW: 0,
    RiskLevel.MEDIUM: 1,
    RiskLevel.HIGH: 2,
}

HIGH_RISK_KEYWORDS = {
    "rm",
    "sudo",
    "chmod",
    "chown",
    "kill",
    "pkill",
    "killall",
    "apt",
    "apt-get",
    "yum",
    "dnf",
    "brew",
    "pip",
    "npm",
    "systemctl",
    "service",
    "dd",
    "mkfs",
}

MEDIUM_RISK_KEYWORDS = {
    "mkdir",
    "cp",
    "mv",
    "touch",
    "tee",
}

LOW_RISK_READONLY = {
    "ls",
    "pwd",
    "find",
    "cat",
    "df",
    "ps",
    "du",
    "head",
    "tail",
    "grep",
    "rg",
    "whoami",
    "uname",
}


def _tokenize_command(command: str) -> list[str]:
    """Return lowercased command tokens, falling back safely on parse errors."""
    try:
        return [token.lower() for token in shlex.split(command)]
    except ValueError:
        return [token.lower() for token in command.split()]


def max_risk_level(levels: list[RiskLevel]) -> RiskLevel:
    return max(levels, key=lambda level: RISK_ORDER[level], default=RiskLevel.LOW)


def classify_command_risk(command: str) -> RiskLevel:
    """Classify command risk conservatively using whole-command heuristics."""
    text = command.strip()
    if not text:
        return RiskLevel.LOW

    lowered = text.lower()
    if "curl" in lowered and ("| bash" in lowered or "| sh" in lowered):
        return RiskLevel.HIGH
    if "wget" in lowered and ("| bash" in lowered or "| sh" in lowered):
        return RiskLevel.HIGH

    tokens = _tokenize_command(text)

    if not tokens:
        return RiskLevel.LOW

    first = tokens[0]

    # Detect high-risk keywords anywhere in chained or compound commands.
    if any(token in HIGH_RISK_KEYWORDS for token in tokens):
        package_managers = {"pip", "npm", "apt", "apt-get", "yum", "dnf", "brew"}
        if any(token in package_managers for token in tokens):
            if any(token == "install" for token in tokens):
                return RiskLevel.HIGH
        else:
            return RiskLevel.HIGH

    if any(op in text for op in ("&&", "||", ";")):
        # Compound commands increase uncertainty, keep classification conservative.
        return RiskLevel.MEDIUM

    if first in HIGH_RISK_KEYWORDS:
        return RiskLevel.HIGH

    if first in MEDIUM_RISK_KEYWORDS:
        return RiskLevel.MEDIUM

    if first in LOW_RISK_READONLY:
        return RiskLevel.LOW

    if any(sym in text for sym in (">", "2>", "&>")):
        return RiskLevel.MEDIUM

    return RiskLevel.MEDIUM
