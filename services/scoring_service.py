def normalize_text(value):
    return str(value).strip().lower() if value is not None else ""


def score_venue(venue, event_data, predicted_expected, predicted_high):
    score = 0
    reasons = []
    risks = []

    event_type = normalize_text(event_data.get("event_type"))
    city = normalize_text(event_data.get("city"))
    preferred_area = normalize_text(event_data.get("preferred_area"))
    indoor_outdoor = normalize_text(event_data.get("indoor_outdoor"))
    budget_max = float(event_data.get("budget_max", 0) or 0)

    venue_city = normalize_text(venue.get("city"))
    venue_locality = normalize_text(venue.get("locality"))
    venue_format = normalize_text(venue.get("indoor_outdoor"))

    venue_event_types = [
        item.strip().lower()
        for item in str(venue.get("event_types", "")).split(",")
        if item.strip()
    ]

    capacity_min = int(venue.get("capacity_min", 0) or 0)
    capacity_max = int(venue.get("capacity_max", 0) or 0)
    base_cost = float(venue.get("base_cost", 0) or 0)
    transit_score = float(venue.get("transit_score", 0) or 0)
    parking_score = float(venue.get("parking_score", 0) or 0)

    if venue_city == city:
        score += 20
        reasons.append("Located in selected city")
    else:
        risks.append("Venue is outside selected city")

    if preferred_area:
        if venue_locality == preferred_area:
            score += 10
            reasons.append("Matches preferred area")
        else:
            risks.append("Does not match preferred area")

    if capacity_min <= predicted_expected <= capacity_max:
        score += 30
        reasons.append("Capacity fits expected attendance well")
    elif capacity_max >= predicted_high:
        score += 24
        reasons.append("Can handle high attendance estimate")
    elif capacity_max >= predicted_expected:
        score += 18
        reasons.append("Can handle expected attendance")
        risks.append("May feel tight if turnout is high")
    else:
        risks.append("Capacity may be too small")

    if budget_max > 0:
        if base_cost <= budget_max:
            score += 20
            reasons.append("Fits within budget")
        else:
            over_by = int(base_cost - budget_max)
            risks.append(f"Exceeds budget by {over_by}")
    else:
        score += 10

    if indoor_outdoor:
        if venue_format == indoor_outdoor:
            score += 10
            reasons.append("Matches indoor/outdoor preference")
        else:
            risks.append("Does not match indoor/outdoor preference")

    if event_type and event_type in venue_event_types:
        score += 10
        reasons.append("Suitable for this event type")

    accessibility = min((transit_score + parking_score) / 2, 10)
    score += accessibility

    if accessibility >= 7:
        reasons.append("Good transport and parking support")

    return {
        "id": venue.get("id"),
        "name": venue.get("name"),
        "city": venue.get("city"),
        "locality": venue.get("locality"),
        "capacity_min": venue.get("capacity_min"),
        "capacity_max": venue.get("capacity_max"),
        "base_cost": venue.get("base_cost"),
        "indoor_outdoor": venue.get("indoor_outdoor"),
        "score": round(score, 2),
        "reasons": reasons[:3],
        "risks": risks[:3]
    }
