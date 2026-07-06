"""Orchestrator: runs the DRAGO agent pipeline over a shared build context.

Stages run in dependency order — each agent reads the accumulated context
and writes its output under its own key. A stage failure doesn't abort the
build; downstream agents degrade gracefully and the failure is recorded in
the trace so the whole run stays inspectable.
"""
from __future__ import annotations

from agents.architect import SiteArchitectAgent
from agents.base import Agent
from agents.deploy import DeploymentAgent
from agents.plugin import PluginAgent
from agents.requirement import RequirementAgent
from agents.security import SecurityAgent
from agents.seo import SEOAgent
from agents.theme import ThemeAgent

DEFAULT_PIPELINE: list[type[Agent]] = [
    RequirementAgent,   # brief -> features
    SiteArchitectAgent, # features -> pages/nav/journeys
    ThemeAgent,         # features -> scored theme selection
    PluginAgent,        # theme gaps -> vetted plugins
    DeploymentAgent,    # workload -> hosting/DNS/SSL/staging plan
    SEOAgent,           # vertical+pages -> schema/sitemap/metadata
    SecurityAgent,      # attack surface -> hardening checklist
]


class Orchestrator:
    def __init__(self, pipeline: list[type[Agent]] | None = None):
        self.pipeline = [cls() for cls in (pipeline or DEFAULT_PIPELINE)]

    def run(self, brief: str) -> dict:
        context: dict = {"brief": brief}
        trace: list[dict] = []
        failed: list[str] = []

        for agent in self.pipeline:
            result = agent.run(context)
            trace.append(result.to_dict())
            if result.status == "ok":
                context[agent.name] = result.output
            else:
                failed.append(agent.name)

        return {
            "status": "ok" if not failed else "partial",
            "brief": brief,
            "failed_stages": failed,
            "plan": {k: v for k, v in context.items() if k != "brief"},
            "trace": trace,
        }
