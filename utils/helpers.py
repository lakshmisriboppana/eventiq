from datetime import datetime


def normalize_text(value):
    return str(value).strip().lower() if value is not None else ""


def clean_text(value):
    return str(value).strip() if value is not None else ""


def safe_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def safe_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def is_valid_datetime(value):
    try:
        datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return True
    except (TypeError, ValueError):
        return False


def format_currency(value):
    amount = safe_float(value, 0)
    return f"₹{amount:,.2f}"


def build_success_response(message, data=None):
    response = {
        "success": True,
        "message": message
    }
    if data is not None:
        response["data"] = data
    return response


def build_error_response(message, errors=None):
    response = {
        "success": False,
        "error": message
    }
    if errors is not None:
        response["details"] = errors
    return response
