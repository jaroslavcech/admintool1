from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class AppConfig:
    openai_api_key: str
    openai_model: str = "gpt-5.4"
    command_timeout_seconds: int = 30
    log_level: str = "INFO"


class ConfigError(ValueError):
    pass


def load_config() -> AppConfig:
    load_dotenv()

    openai_api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not openai_api_key:
        raise ConfigError("Missing required environment variable: OPENAI_API_KEY")

    model = os.getenv("OPENAI_MODEL", "gpt-5.4").strip() or "gpt-5.4"

    timeout_raw = os.getenv("COMMAND_TIMEOUT_SECONDS", "30").strip() or "30"
    try:
        timeout_seconds = int(timeout_raw)
    except ValueError as exc:
        raise ConfigError("COMMAND_TIMEOUT_SECONDS must be an integer") from exc

    if timeout_seconds <= 0:
        raise ConfigError("COMMAND_TIMEOUT_SECONDS must be greater than 0")

    log_level = os.getenv("LOG_LEVEL", "INFO").strip().upper() or "INFO"

    return AppConfig(
        openai_api_key=openai_api_key,
        openai_model=model,
        command_timeout_seconds=timeout_seconds,
        log_level=log_level,
    )
