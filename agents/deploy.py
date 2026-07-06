"""Deployment Agent: hosting tier, DNS/SSL and staging plan for the build."""
from __future__ import annotations

from agents.base import Agent


class DeploymentAgent(Agent):
    name = "deployment"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        features = set(context.get("requirements", {}).get("features", []))
        pages = context.get("architecture", {}).get("pages", [])
        reasoning = []

        # Size hosting to the workload: dynamic commerce needs more headroom
        # than a brochure site.
        if features & {"ecommerce", "cart_checkout", "online_ordering", "booking_engine"}:
            tier = "business"
            reasoning.append("Transactional features present -> 'business' hosting tier (dedicated resources, object cache)")
        elif len(pages) > 8:
            tier = "growth"
            reasoning.append(f"{len(pages)} pages -> 'growth' tier for headroom")
        else:
            tier = "starter"
            reasoning.append("Static-leaning site -> 'starter' tier is sufficient")

        plan = {
            "hosting_tier": tier,
            "dns": ["A @ -> host", "CNAME www -> @", "CAA issue letsencrypt.org"],
            "ssl": "letsencrypt_auto_renew",
            "environments": ["staging", "production"],
            "rollout": ["provision staging", "install theme+plugins", "content load", "QA gate", "promote to production"],
        }
        reasoning.append("Staging-first rollout with QA gate before production promotion")
        return plan, reasoning


class SiteDeployer:
    """Applies a deployment plan produced by DeploymentAgent."""

    def __init__(self, plan: dict):
        self.plan = plan

    def apply(self) -> dict:
        # ponytail: one-step deploy stub; real flow needs hosting credentials and env
        return {
            "status": "ok",
            "action": "deploy",
            "plan": self.plan,
        }
