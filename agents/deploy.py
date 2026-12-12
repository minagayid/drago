"""Deployment boundary for DRAGO.

The repository can produce and review a deployment plan offline. It does not
pretend to deploy without a configured provider, credentials, and approval.
"""

from __future__ import annotations


def deployment_blockers() -> dict:
    """Shared preflight details for the planner and the blocked execution path."""
    return {
        "reason": "No hosting adapter is configured. This planner cannot publish a site.",
        "required_before_execution": [
            "hosting adapter", "hosting provider", "domain", "credentials", "explicit approval"
        ],
    }


class SiteDeployer:
    def __init__(self, plan: dict):
        self.plan = plan

    def apply(self, *, execute: bool = False) -> dict:
        """Return a truthful dry-run result; never mutate a remote service."""
        if not execute:
            return {
                "status": "dry_run",
                "action": "deploy",
                "side_effects": [],
                "plan": self.plan,
            }
        return {
            "status": "blocked",
            "action": "deploy",
            "side_effects": [],
            **deployment_blockers(),
            "plan": self.plan,
        }
