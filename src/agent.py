from __future__ import annotations

import asyncio
import os

from agents import Agent, Runner

from .models import AgentCommandProposal

SYSTEM_PROMPT = """
You are a shell command planner.
Convert user natural language requests into safe and useful bash command proposals.
Return structured output only using the provided schema.

Rules:
- If request is not suitable for shell execution, set bash_command to null and explain why.
- Use concise explanation.
- Provide realistic risk_level: low, medium, or high.
- Set requires_confirmation=true for high-risk or ambiguous actions.
- Prefer read-only commands when possible.
""".strip()


class BashCommandAgent:
    def __init__(self, model: str) -> None:
        self._agent = Agent(
            name="bash-command-planner",
            instructions=SYSTEM_PROMPT,
            model=model,
            output_type=AgentCommandProposal,
        )

    async def _suggest_async(self, user_prompt: str) -> AgentCommandProposal:
        result = await Runner.run(self._agent, user_prompt)
        return result.final_output

    def suggest(self, user_prompt: str) -> AgentCommandProposal:
        # Ensure API key from config is also visible to SDK lookup in env.
        if "OPENAI_API_KEY" not in os.environ:
            raise RuntimeError("OPENAI_API_KEY is not set in environment.")
        return asyncio.run(self._suggest_async(user_prompt))
