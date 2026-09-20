"""Deployment boundary for DRAGO.

The repository can produce and review a deployment plan offline. It does not
pretend to deploy without a configured provider, credentials, and approval.
"""

from __future__ import annotations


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
            "reason": "No hosting adapter or credentials are configured.",
            "required_before_execution": ["hosting provider", "domain", "credentials", "explicit approval"],
            "plan": self.plan,
        }
