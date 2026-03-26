from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Pattern


@dataclass(frozen=True)
class RedactionRule:
    pattern: Pattern[str]
    replacement: str


def _build_rules() -> list[RedactionRule]:
    return [
        RedactionRule(
            re.compile(r"(--password\s+)([^\s]+)", re.IGNORECASE),
            r"\1********",
        ),
        RedactionRule(
            re.compile(r"(password\s*=\s*)([^\s'\";]+)", re.IGNORECASE),
            r"\1********",
        ),
        RedactionRule(
            re.compile(r"(Authorization\s*:\s*Bearer\s+)([^\s'\"]+)", re.IGNORECASE),
            r"\1********",
        ),
        RedactionRule(
            re.compile(r"((?:OPENAI|AWS|GITHUB|AZURE)_[A-Z0-9_]*KEY\s*=\s*)([^\s'\"]+)", re.IGNORECASE),
            r"\1********",
        ),
        RedactionRule(
            re.compile(r"((?:api[_-]?key|token|secret)\s*[=:]\s*)([^\s'\";]+)", re.IGNORECASE),
            r"\1********",
        ),
        RedactionRule(
            re.compile(r"(Bearer\s+)([A-Za-z0-9._~+/-]+=*)", re.IGNORECASE),
            r"\1********",
        ),
        RedactionRule(
            re.compile(r"((?:postgres|mysql|mongodb(?:\+srv)?|redis):\/\/[^:\s]+:)([^@\s]+)(@)", re.IGNORECASE),
            r"\1********\3",
        ),
    ]


DEFAULT_RULES = _build_rules()


def mask_sensitive_text(text: str, rules: list[RedactionRule] | None = None) -> str:
    if not text:
        return text

    masked = text
    for rule in rules or DEFAULT_RULES:
        masked = rule.pattern.sub(rule.replacement, masked)
    return masked
