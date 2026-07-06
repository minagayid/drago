"""Site Architect Agent: features -> pages, navigation and user journeys."""
from __future__ import annotations

from agents.base import Agent

# Which page a feature lives on. Features not listed here are site-wide
# capabilities (analytics, responsive_design, ...) rather than pages.
FEATURE_PAGES = {
    "appointment_booking": "book-appointment",
    "service_pages": "services",
    "team_profiles": "team",
    "patient_forms": "patient-forms",
    "reviews": "reviews",
    "menu": "menu",
    "reservations": "reservations",
    "online_ordering": "order-online",
    "gallery": "gallery",
    "ecommerce": "shop",
    "product_catalog": "shop",
    "cart_checkout": "checkout",
    "project_pages": "projects",
    "about": "about",
    "testimonials": "testimonials",
    "posts": "blog",
    "categories": "blog",
    "newsletter": "newsletter",
    "practice_areas": "practice-areas",
    "attorney_profiles": "attorneys",
    "consultation_booking": "book-consultation",
    "case_results": "case-results",
    "class_schedule": "schedule",
    "membership_signup": "join",
    "trainer_profiles": "trainers",
    "pricing_tables": "pricing",
    "room_listings": "rooms",
    "booking_engine": "book",
    "amenities": "amenities",
    "contact_form": "contact",
}


class SiteArchitectAgent(Agent):
    name = "architecture"

    def analyze(self, context: dict) -> tuple[dict, list[str]]:
        features = context.get("requirements", {}).get("features", [])
        reasoning = [f"Designing information architecture for {len(features)} features"]

        pages = ["home"]
        for feature in features:
            page = FEATURE_PAGES.get(feature)
            if page and page not in pages:
                pages.append(page)
        reasoning.append(f"Derived {len(pages)} pages: {', '.join(pages)}")

        # Primary navigation: keep it shallow; overflow goes into the footer.
        primary_nav = pages[:6]
        footer_nav = pages[6:]
        if footer_nav:
            reasoning.append(
                f"Navigation exceeds 6 items; moved {len(footer_nav)} pages to footer: "
                + ", ".join(footer_nav)
            )
        else:
            reasoning.append("All pages fit in primary navigation")

        journey = ["home"]
        for goal_page in ("book-appointment", "book-consultation", "checkout", "reservations", "join", "book", "contact"):
            if goal_page in pages:
                journey.append(goal_page)
                reasoning.append(f"Primary user journey: home -> {goal_page} (conversion goal)")
                break

        return {"pages": pages, "primary_nav": primary_nav, "footer_nav": footer_nav, "user_journey": journey}, reasoning
