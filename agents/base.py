"""Shared agent contract for the DRAGO pipeline.

Every agent receives the mutable build context (the accumulated output of
earlier stages) and returns an AgentResult. The orchestrator merges each
result's ``output`` back into the context under the agent's key, so later
agents can reason over earlier decisions.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class AgentResult:
    """Outcome of a single agent stage."""

    agent: str
    status: str  # "ok" | "error"
    output: dict = field(default_factory=dict)
    reasoning: list[str] = field(default_factory=list)
    error: str | None = None

    def to_dict(self) -> dict:
        return {
            "agent": self.agent,
            "status": self.status,
            "output": self.output,
            "reasoning": self.reasoning,
            "error": self.error,
        }


class Agent(ABC):
    """Base class for all DRAGO agents.

    Subclasses set ``name`` (the context key their output is stored under)
    and implement ``analyze``, returning (output, reasoning_steps).
    """

    name: str = "agent"

    def run(self, context: dict) -> AgentResult:
        try:
            output, reasoning = self.analyze(context)
            return AgentResult(agent=self.name, status="ok", output=output, reasoning=reasoning)
        except Exception as exc:  # keep the pipeline inspectable on failure
            return AgentResult(
                agent=self.name,
                status="error",
                error=f"{type(exc).__name__}: {exc}",
            )

    @abstractmethod
    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        """Produce this stage's decisions plus the reasoning behind them."""
