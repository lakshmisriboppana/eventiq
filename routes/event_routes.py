from flask import Blueprint, request, jsonify

from models.event_model import (
    create_event,
    get_all_events,
    get_event_by_id,
    update_event,
    delete_event
)


event_bp = Blueprint("event_bp", __name__)


@event_bp.route("/events", methods=["GET"])
def fetch_events():
    events = get_all_events()
    return jsonify(events), 200


@event_bp.route("/events/<int:event_id>", methods=["GET"])
def fetch_event(event_id):
    event = get_event_by_id(event_id)

    if not event:
        return jsonify({"error": "Event not found"}), 404

    return jsonify(event), 200


@event_bp.route("/events", methods=["POST"])
def add_event():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No input data provided"}), 400

    required_fields = [
        "event_type",
        "visibility",
        "expected_invitees",
        "city",
        "event_datetime",
        "indoor_outdoor",
        "ticket_type"
    ]

    missing_fields = [field for field in required_fields if data.get(field) in [None, ""]]
    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "missing_fields": missing_fields
        }), 400

    try:
        event_data = {
            "event_type": str(data["event_type"]).strip(),
            "visibility": str(data["visibility"]).strip().lower(),
            "expected_invitees": int(data["expected_invitees"]),
            "city": str(data["city"]).strip(),
            "preferred_area": str(data.get("preferred_area", "")).strip(),
            "event_datetime": str(data["event_datetime"]).strip(),
            "indoor_outdoor": str(data["indoor_outdoor"]).strip().lower(),
            "ticket_type": str(data["ticket_type"]).strip().lower(),
            "ticket_price": float(data.get("ticket_price", 0) or 0),
            "budget_max": float(data.get("budget_max", 0) or 0)
        }
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid numeric value in event data"}), 400

    if event_data["expected_invitees"] <= 0:
        return jsonify({"error": "expected_invitees must be greater than 0"}), 400

    event_id = create_event(event_data)
    created_event = get_event_by_id(event_id)

    return jsonify({
        "message": "Event created successfully",
        "event": created_event
    }), 201


@event_bp.route("/events/<int:event_id>", methods=["PUT"])
def edit_event(event_id):
    existing_event = get_event_by_id(event_id)
    if not existing_event:
        return jsonify({"error": "Event not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    required_fields = [
        "event_type",
        "visibility",
        "expected_invitees",
        "city",
        "event_datetime",
        "indoor_outdoor",
        "ticket_type"
    ]

    missing_fields = [field for field in required_fields if data.get(field) in [None, ""]]
    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "missing_fields": missing_fields
        }), 400

    try:
        event_data = {
            "event_type": str(data["event_type"]).strip(),
            "visibility": str(data["visibility"]).strip().lower(),
            "expected_invitees": int(data["expected_invitees"]),
            "city": str(data["city"]).strip(),
            "preferred_area": str(data.get("preferred_area", "")).strip(),
            "event_datetime": str(data["event_datetime"]).strip(),
            "indoor_outdoor": str(data["indoor_outdoor"]).strip().lower(),
            "ticket_type": str(data["ticket_type"]).strip().lower(),
            "ticket_price": float(data.get("ticket_price", 0) or 0),
            "budget_max": float(data.get("budget_max", 0) or 0)
        }
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid numeric value in event data"}), 400

    if event_data["expected_invitees"] <= 0:
        return jsonify({"error": "expected_invitees must be greater than 0"}), 400

    update_event(event_id, event_data)
    updated_event = get_event_by_id(event_id)

    return jsonify({
        "message": "Event updated successfully",
        "event": updated_event
    }), 200


@event_bp.route("/events/<int:event_id>", methods=["DELETE"])
def remove_event(event_id):
    existing_event = get_event_by_id(event_id)
    if not existing_event:
        return jsonify({"error": "Event not found"}), 404

    delete_event(event_id)

    return jsonify({
        "message": "Event deleted successfully",
        "event_id": event_id
    }), 200
