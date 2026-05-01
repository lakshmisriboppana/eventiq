def normalize_text(value):
    return str(value).strip().lower() if value is not None else ""


def calculate_attendance(expected_invitees, visibility, ticket_type, ticket_price):
    visibility_map = {
        "low": 0.50,
        "medium": 0.65,
        "high": 0.80
    }

    turnout_rate = visibility_map.get(normalize_text(visibility), 0.65)
    ticket_type = normalize_text(ticket_type)

    if ticket_type == "paid":
        if ticket_price > 1000:
            turnout_rate -= 0.15
        elif ticket_price > 500:
            turnout_rate -= 0.10
        elif ticket_price > 0:
            turnout_rate -= 0.05
    else:
        turnout_rate += 0.05

    turnout_rate = max(0.30, min(turnout_rate, 0.95))

    predicted_expected = int(expected_invitees * turnout_rate)
    predicted_low = max(0, int(predicted_expected * 0.85))
    predicted_high = max(predicted_expected, int(predicted_expected * 1.15))

    if turnout_rate >= 0.75:
        confidence = "high"
    elif turnout_rate >= 0.55:
        confidence = "medium"
    else:
        confidence = "low"

    return {
        "predicted_low": predicted_low,
        "predicted_expected": predicted_expected,
        "predicted_high": predicted_high,
        "confidence": confidence
    }
