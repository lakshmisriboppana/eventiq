from utils.helpers import (
    normalize_text,
    clean_text,
    safe_int,
    safe_float,
    is_valid_datetime
)


def validate_required_fields(data, required_fields):
    missing_fields = [field for field in required_fields if data.get(field) in [None, ""]]
    return missing_fields


def validate_prediction_payload(data):
    if not data:
        return False, {
            "error": "No input data provided"
        }

    required_fields = [
        "event_type",
        "visibility",
        "expected_invitees",
        "city",
        "event_datetime",
        "indoor_outdoor",
        "ticket_type"
    ]

    missing_fields = validate_required_fields(data, required_fields)
    if missing_fields:
        return False, {
            "error": "Missing required fields",
            "missing_fields": missing_fields
        }

    event_data = {
        "event_type": clean_text(data.get("event_type")),
        "visibility": normalize_text(data.get("visibility")),
        "expected_invitees": safe_int(data.get("expected_invitees"), -1),
        "city": clean_text(data.get("city")),
        "preferred_area": clean_text(data.get("preferred_area")),
        "event_datetime": clean_text(data.get("event_datetime")),
        "indoor_outdoor": normalize_text(data.get("indoor_outdoor")),
        "ticket_type": normalize_text(data.get("ticket_type")),
        "ticket_price": safe_float(data.get("ticket_price"), 0),
        "budget_max": safe_float(data.get("budget_max"), 0)
    }

    if event_data["expected_invitees"] <= 0:
        return False, {
            "error": "expected_invitees must be greater than 0"
        }

    if event_data["visibility"] not in ["low", "medium", "high"]:
        return False, {
            "error": "visibility must be one of: low, medium, high"
        }

    if event_data["indoor_outdoor"] not in ["indoor", "outdoor"]:
        return False, {
            "error": "indoor_outdoor must be either indoor or outdoor"
        }

    if event_data["ticket_type"] not in ["free", "paid"]:
        return False, {
            "error": "ticket_type must be either free or paid"
        }

    if event_data["ticket_price"] < 0:
        return False, {
            "error": "ticket_price cannot be negative"
        }

    if event_data["budget_max"] < 0:
        return False, {
            "error": "budget_max cannot be negative"
        }

    if event_data["ticket_type"] == "free":
        event_data["ticket_price"] = 0

    if not is_valid_datetime(event_data["event_datetime"]):
        return False, {
            "error": "event_datetime must be a valid ISO datetime string"
        }

    return True, event_data
