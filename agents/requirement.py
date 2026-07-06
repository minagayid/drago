"""Requirement Agent: turn a free-text business brief into required features."""
from __future__ import annotations

from agents.base import Agent

# Keyword-driven domain knowledge. Each vertical maps to the features a site
# in that vertical is expected to ship with. Deterministic on purpose: the
# reasoning trace must be reproducible and testable without an LLM.
VERTICALS = {
    "dental": ["appointment_booking", "service_pages", "team_profiles", "patient_forms", "reviews"],
    "clinic": ["appointment_booking", "service_pages", "team_profiles", "patient_forms", "reviews"],
    "restaurant": ["menu", "reservations", "online_ordering", "gallery", "reviews"],
    "shop": ["ecommerce", "product_catalog", "cart_checkout", "inventory", "reviews"],
    "store": ["ecommerce", "product_catalog", "cart_checkout", "inventory", "reviews"],
    "ecommerce": ["ecommerce", "product_catalog", "cart_checkout", "inventory", "reviews"],
    "portfolio": ["gallery", "project_pages", "about", "testimonials"],
    "blog": ["posts", "categories", "comments", "newsletter"],
    "law": ["practice_areas", "attorney_profiles", "consultation_booking", "case_results"],
    "gym": ["class_schedule", "membership_signup", "trainer_profiles", "pricing_tables"],
    "hotel": ["room_listings", "booking_engine", "gallery", "amenities", "reviews"],
}

BASELINE_FEATURES = ["contact_form", "responsive_design", "analytics", "seo_basics"]


class RequirementAgent(Agent):
    name = "requirements"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        brief = context.get("brief", "").lower()
        reasoning = [f"Parsing brief: {context.get('brief', '')!r}"]

        matched_vertical = None
        features: list[str] = []
        for keyword, vertical_features in VERTICALS.items():
            if keyword in brief:
                matched_vertical = keyword
                features = list(vertical_features)
                reasoning.append(
                    f"Matched vertical '{keyword}' -> features: {', '.join(vertical_features)}"
                )
                break

        if matched_vertical is None:
            features = ["service_pages", "about", "gallery"]
            reasoning.append("No known vertical matched; falling back to generic brochure-site features")

        for feature in BASELINE_FEATURES:
            if feature not in features:
                features.append(feature)
        reasoning.append(f"Added baseline features every site needs: {', '.join(BASELINE_FEATURES)}")

        return {"vertical": matched_vertical or "generic", "features": features}, reasoning
