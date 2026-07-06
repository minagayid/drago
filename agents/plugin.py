"""Plugin Agent: map features the theme doesn't cover to vetted plugins."""
from __future__ import annotations

from agents.base import Agent

# Vetted plugin registry: feature -> plugin. Only one plugin per job to keep
# the install lean; every extra plugin is attack surface and page weight.
PLUGIN_REGISTRY = {
    "appointment_booking": "Amelia Booking",
    "consultation_booking": "Amelia Booking",
    "reservations": "OpenTable Widget",
    "online_ordering": "GloriaFood",
    "ecommerce": "WooCommerce",
    "product_catalog": "WooCommerce",
    "cart_checkout": "WooCommerce",
    "inventory": "WooCommerce",
    "reviews": "Site Reviews",
    "patient_forms": "Gravity Forms",
    "contact_form": "WPForms Lite",
    "newsletter": "MailPoet",
    "comments": "wpDiscuz",
    "analytics": "Site Kit by Google",
    "seo_basics": "Rank Math SEO",
    "membership_signup": "Paid Memberships Pro",
    "booking_engine": "Hotel Booking by MotoPress",
    "class_schedule": "Timetable and Event Schedule",
}


class PluginAgent(Agent):
    name = "plugins"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        features = context.get("requirements", {}).get("features", [])
        theme = context.get("theme", {})
        theme_covered: set[str] = set()
        for candidate in theme.get("candidates", []):
            if candidate["name"] == theme.get("selected"):
                theme_covered = set(candidate["covers"])
                break
        reasoning = ["Mapping only theme gaps to plugins (native theme support preferred)"]

        plugins: dict[str, str] = {}
        unresolved: list[str] = []
        for feature in features:
            if feature in theme_covered:
                reasoning.append(f"'{feature}': covered natively by theme, no plugin needed")
                continue
            plugin = PLUGIN_REGISTRY.get(feature)
            if plugin:
                if plugin not in plugins.values():
                    plugins[feature] = plugin
                    reasoning.append(f"'{feature}' -> {plugin}")
                else:
                    reasoning.append(f"'{feature}': already handled by {plugin} (deduplicated)")
            elif feature in ("responsive_design",):
                reasoning.append(f"'{feature}': theme-level concern, skipping")
            else:
                unresolved.append(feature)
                reasoning.append(f"'{feature}': no vetted plugin; flagging for custom work")

        reasoning.append(f"Final install list: {len(set(plugins.values()))} plugins")
        return {"install": sorted(set(plugins.values())), "mapping": plugins, "unresolved": unresolved}, reasoning
