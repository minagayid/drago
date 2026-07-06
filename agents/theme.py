"""Theme Agent: score candidate themes against site requirements."""
from __future__ import annotations

from agents.base import Agent

# Curated theme catalogue with the capabilities each theme ships natively.
# Native support beats plugin retrofits, so scoring rewards coverage.
THEME_CATALOGUE = [
    {"name": "Astra", "supports": ["ecommerce", "service_pages", "responsive_design", "seo_basics", "gallery"], "weight_kb": 50},
    {"name": "MedCare", "supports": ["appointment_booking", "service_pages", "team_profiles", "patient_forms", "responsive_design"], "weight_kb": 120},
    {"name": "Rosa2", "supports": ["menu", "reservations", "gallery", "responsive_design"], "weight_kb": 140},
    {"name": "Storefront", "supports": ["ecommerce", "product_catalog", "cart_checkout", "inventory", "responsive_design"], "weight_kb": 90},
    {"name": "Kalium", "supports": ["gallery", "project_pages", "testimonials", "responsive_design"], "weight_kb": 160},
    {"name": "GeneratePress", "supports": ["posts", "categories", "responsive_design", "seo_basics", "service_pages"], "weight_kb": 30},
]


class ThemeAgent(Agent):
    name = "theme"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        features = set(context.get("requirements", {}).get("features", []))
        reasoning = ["Scoring theme catalogue: +2 per natively supported feature, -1 per 100KB weight (performance)"]

        scored = []
        for theme in THEME_CATALOGUE:
            covered = features & set(theme["supports"])
            score = 2 * len(covered) - theme["weight_kb"] / 100
            scored.append({"name": theme["name"], "score": round(score, 2), "covers": sorted(covered)})
            reasoning.append(
                f"{theme['name']}: covers {len(covered)}/{len(features)} features, "
                f"{theme['weight_kb']}KB -> score {score:.2f}"
            )

        scored.sort(key=lambda t: t["score"], reverse=True)
        selected = scored[0]
        uncovered = sorted(features - set(selected["covers"]))
        reasoning.append(f"Selected '{selected['name']}' (score {selected['score']})")
        if uncovered:
            reasoning.append(f"Gaps to fill via plugins: {', '.join(uncovered)}")

        return {"selected": selected["name"], "score": selected["score"], "candidates": scored[:3], "uncovered_features": uncovered}, reasoning
