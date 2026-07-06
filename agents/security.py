"""Security Agent: hardening checklist sized to the site's attack surface."""
from __future__ import annotations

from agents.base import Agent

BASELINE = [
    "web_application_firewall",
    "automatic_core_updates",
    "daily_offsite_backups",
    "login_rate_limiting",
    "two_factor_admin_auth",
    "malware_scanning",
]


class SecurityAgent(Agent):
    name = "security"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        features = set(context.get("requirements", {}).get("features", []))
        plugins = context.get("plugins", {}).get("install", [])
        measures = list(BASELINE)
        reasoning = [f"Baseline hardening ({len(BASELINE)} measures) applies to every site"]

        risk = "low"
        if features & {"ecommerce", "cart_checkout"}:
            measures += ["pci_dss_checklist", "tls_enforced_sitewide", "fraud_screening"]
            risk = "high"
            reasoning.append("Payment flows detected -> PCI-DSS checklist, forced TLS, fraud screening; risk raised to high")
        if features & {"patient_forms",}:
            measures += ["form_data_encryption_at_rest", "hipaa_review"]
            risk = "high"
            reasoning.append("Patient data collected -> encryption at rest + HIPAA review; risk raised to high")
        if len(plugins) > 5:
            measures.append("plugin_update_monitoring")
            reasoning.append(f"{len(plugins)} plugins installed -> continuous plugin CVE monitoring")
            if risk == "low":
                risk = "medium"

        reasoning.append(f"Final risk classification: {risk}")
        return {"risk": risk, "measures": measures}, reasoning
