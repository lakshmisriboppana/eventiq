from models.venue_model import get_all_venues
from services.scoring_service import score_venue, normalize_text


def recommend_venues(event_data, predicted_expected, predicted_high):
    venues = get_all_venues()
    ranked = []

    selected_city = normalize_text(event_data.get("city"))
    preferred_format = normalize_text(event_data.get("indoor_outdoor"))
    budget_max = float(event_data.get("budget_max", 0) or 0)

    for venue in venues:
        venue_city = normalize_text(venue.get("city"))
        venue_format = normalize_text(venue.get("indoor_outdoor"))
        venue_capacity_max = int(venue.get("capacity_max", 0) or 0)
        venue_cost = float(venue.get("base_cost", 0) or 0)

        if selected_city and venue_city != selected_city:
            continue

        if preferred_format and venue_format != preferred_format:
            continue

        if venue_capacity_max < predicted_expected:
            continue

        if budget_max > 0 and venue_cost > budget_max * 1.25:
            continue

        ranked.append(
            score_venue(
                venue=venue,
                event_data=event_data,
                predicted_expected=predicted_expected,
                predicted_high=predicted_high
            )
        )

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:3]
