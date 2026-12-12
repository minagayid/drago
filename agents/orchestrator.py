"""Deterministic, offline planning pipeline for DRAGO."""

from __future__ import annotations

import re

from .deploy import deployment_blockers


_AGENTS = (
    "requirements",
    "architecture",
    "theme",
    "plugins",
    "deployment",
    "seo",
    "security",
)


class Orchestrator:
    """Turn a site brief into an inspectable plan without external side effects."""

    def run(self, brief: str) -> dict:
        normalized = " ".join(str(brief).split())
        if not normalized:
            raise ValueError("brief must contain at least one non-space character")

        words = set(re.findall(r"[a-z0-9]+", normalized.lower()))
        pages = ["home", "about", "contact"]
        if words & {"blog", "content", "news"}:
            pages.append("blog")
        if words & {"book", "booking", "appointment", "appointments"}:
            pages.append("booking")
        if words & {"shop", "store", "ecommerce", "e-commerce"}:
            pages.append("shop")

        requirements = {
            "brief": normalized,
            "pages": pages,
            "audience": "prospective customers",
            "content_inputs": ["brand name", "service descriptions", "contact details"],
            "data_boundary": "public business information only",
        }
        theme = "professional-service" if words & {"clinic", "dental", "law", "consulting"} else "clean-business"
        plugins = ["contact-form", "seo-basics"]
        if "booking" in pages:
            plugins.append("appointment-booking")
        if "shop" in pages:
            plugins.append("commerce")

        steps = {
            "requirements": {"status": "complete", "output": requirements},
            "architecture": {
                "status": "complete",
                "output": {"navigation": pages, "mobile_first": True, "accessibility": "WCAG review required"},
            },
            "theme": {"status": "complete", "output": {"selection": theme, "reason": "deterministic brief keyword match"}},
            "plugins": {"status": "complete", "output": {"recommended": plugins, "selection_policy": "vetted and least-privilege"}},
            "deployment": {
                "status": "blocked",
                "output": {"provider": None, **deployment_blockers()},
            },
            "seo": {
                "status": "complete",
                "output": {"title_template": f"{normalized} | Official Site", "deliverables": ["metadata", "sitemap", "robots policy"]},
            },
            "security": {
                "status": "complete",
                "output": {"checks": ["HTTPS", "least-privilege admin", "backups", "dependency review", "form abuse limits"]},
            },
        }
        return {
            "status": "planned",
            "brief": normalized,
            "execution": "offline-deterministic",
            "agents": list(_AGENTS),
            "steps": steps,
            "next_actions": [
                "Confirm the site owner, domain, hosting provider, and content source.",
                "Review the generated pages, theme, and plugin choices.",
                "Configure credentials only after an explicit deployment approval.",
            ],
        }
