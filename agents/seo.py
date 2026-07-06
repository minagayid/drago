"""SEO Agent: schema.org types, metadata plan and sitemap for the site."""
from __future__ import annotations

from agents.base import Agent

VERTICAL_SCHEMA = {
    "dental": "Dentist",
    "clinic": "MedicalClinic",
    "restaurant": "Restaurant",
    "shop": "Store",
    "store": "Store",
    "ecommerce": "OnlineStore",
    "law": "LegalService",
    "gym": "ExerciseGym",
    "hotel": "Hotel",
    "blog": "Blog",
    "portfolio": "ProfessionalService",
}


class SEOAgent(Agent):
    name = "seo"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        vertical = context.get("requirements", {}).get("vertical", "generic")
        pages = context.get("architecture", {}).get("pages", ["home"])
        brief = context.get("brief", "")

        schema_type = VERTICAL_SCHEMA.get(vertical, "LocalBusiness")
        reasoning = [f"Vertical '{vertical}' -> schema.org type '{schema_type}'"]

        sitemap = [f"/{p}" if p != "home" else "/" for p in pages]
        reasoning.append(f"Sitemap covers all {len(sitemap)} pages")

        metadata = {
            page: {"title_pattern": f"{page.replace('-', ' ').title()} | {{site_name}}", "indexable": page not in ("checkout", "patient-forms")}
            for page in pages
        }
        noindex = [p for p, m in metadata.items() if not m["indexable"]]
        if noindex:
            reasoning.append(f"Excluding transactional/private pages from index: {', '.join(noindex)}")

        return {
            "schema_type": schema_type,
            "sitemap": sitemap,
            "metadata": metadata,
            "keywords_seed": [w for w in brief.lower().split() if len(w) > 3][:8],
        }, reasoning
