from __future__ import annotations

import os
from typing import Iterable

from .agent import BashCommandAgent
from .command_executor import CommandExecutor
from .config import ConfigError, load_config
from .logger_setup import setup_logger
from .masking import mask_sensitive_text
from .models import AgentCommandProposal, RiskLevel
from .risk import classify_command_risk, max_risk_level

HELP_TEXT = """
Commands:
  help          Show this help
  exit | quit   Exit the application

Usage:
  Type natural language requests, e.g.:
  - list files in current directory
  - find all pdf files
  - show disk usage
""".strip()


def _normalize_commands(proposal: AgentCommandProposal) -> list[str]:
    return proposal.commands()


def _render_commands(commands: Iterable[str]) -> str:
    return "\n".join(f"  - {mask_sensitive_text(cmd)}" for cmd in commands)


def _confirm_execution() -> bool:
    """Ask user for explicit execution confirmation."""
    answer = input("Confirm execution? [y/N]: ").strip().lower()
    return answer in {"y", "yes"}


def run_console() -> None:
    try:
        config = load_config()
    except ConfigError as exc:
        print(f"Configuration error: {exc}")
        return

    os.environ["OPENAI_API_KEY"] = config.openai_api_key

    logger = setup_logger(config.log_level)
    agent = BashCommandAgent(model=config.openai_model)
    executor = CommandExecutor(timeout_seconds=config.command_timeout_seconds)

    print("Bash Agent Console started. Type 'help' for usage, 'exit' to quit.")

    while True:
        try:
            user_prompt = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            break

        if not user_prompt:
            continue

        lowered = user_prompt.lower()
        if lowered in {"exit", "quit"}:
            print("Goodbye.")
            break
        if lowered == "help":
            print(HELP_TEXT)
            continue

        try:
            proposal = agent.suggest(user_prompt)
        except Exception as exc:
            logger.exception("Agent call failed")
            print(f"Agent error: {exc}")
            continue

        commands = _normalize_commands(proposal)
        masked_commands = [mask_sensitive_text(c) for c in commands]

        logger.info("user_prompt=%s", mask_sensitive_text(user_prompt))
        logger.info("agent_proposal_raw=REDACTED")
        logger.info("agent_proposal_masked=%s", masked_commands)

        if proposal.explanation:
            print(f"Explanation: {proposal.explanation}")

        if not commands:
            print("No executable command proposed.")
            continue

        local_risk = max_risk_level([classify_command_risk(cmd) for cmd in commands])
        effective_risk = max_risk_level([proposal.risk_level, local_risk])
        requires_confirmation = proposal.requires_confirmation or effective_risk == RiskLevel.HIGH

        print(f"Risk level: {effective_risk.value}")
        print("Proposed command(s):")
        print(_render_commands(commands))

        if requires_confirmation:
            print("This action requires explicit confirmation.")
            if not _confirm_execution():
                print("Execution cancelled.")
                logger.info("execution_cancelled=true")
                continue

        for idx, cmd in enumerate(commands, start=1):
            print(f"\n--- Running command {idx}/{len(commands)} ---")
            print(mask_sensitive_text(cmd))

            result = executor.execute(cmd)

            logger.info(
                "execution_result masked=%s exit_code=%s timed_out=%s stdout=%s stderr=%s",
                mask_sensitive_text(cmd),
                result.exit_code,
                result.timed_out,
                mask_sensitive_text(result.stdout),
                mask_sensitive_text(result.stderr),
            )

            print(f"Exit code: {result.exit_code}")
            print("STDOUT:")
            print(result.stdout if result.stdout else "<empty>")
            print("STDERR:")
            print(result.stderr if result.stderr else "<empty>")
