from flask import Blueprint, request, jsonify

from models.venue_model import (
    create_venue,
    get_all_venues,
    get_venue_by_id,
    get_venues_by_city,
    update_venue,
    delete_venue
)


venue_bp = Blueprint("venue_bp", __name__)


@venue_bp.route("/venues", methods=["GET"])
def fetch_venues():
    city = request.args.get("city")

    if city:
        venues = get_venues_by_city(city)
    else:
        venues = get_all_venues()

    return jsonify(venues), 200


@venue_bp.route("/venues/<int:venue_id>", methods=["GET"])
def fetch_venue(venue_id):
    venue = get_venue_by_id(venue_id)

    if not venue:
        return jsonify({"error": "Venue not found"}), 404

    return jsonify(venue), 200


@venue_bp.route("/venues", methods=["POST"])
def add_venue():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No input data provided"}), 400

    required_fields = [
        "name",
        "city",
        "capacity_min",
        "capacity_max",
        "base_cost",
        "indoor_outdoor"
    ]

    missing_fields = [field for field in required_fields if data.get(field) in [None, ""]]
    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "missing_fields": missing_fields
        }), 400

    try:
        venue_data = {
            "name": str(data["name"]).strip(),
            "city": str(data["city"]).strip(),
            "locality": str(data.get("locality", "")).strip(),
            "capacity_min": int(data["capacity_min"]),
            "capacity_max": int(data["capacity_max"]),
            "base_cost": float(data["base_cost"]),
            "transit_score": float(data.get("transit_score", 0) or 0),
            "parking_score": float(data.get("parking_score", 0) or 0),
            "indoor_outdoor": str(data["indoor_outdoor"]).strip().lower(),
            "event_types": str(data.get("event_types", "")).strip()
        }
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid numeric value in venue data"}), 400

    if venue_data["capacity_min"] > venue_data["capacity_max"]:
        return jsonify({"error": "capacity_min cannot be greater than capacity_max"}), 400

    venue_id = create_venue(venue_data)
    created_venue = get_venue_by_id(venue_id)

    return jsonify({
        "message": "Venue created successfully",
        "venue": created_venue
    }), 201


@venue_bp.route("/venues/<int:venue_id>", methods=["PUT"])
def edit_venue(venue_id):
    existing_venue = get_venue_by_id(venue_id)
    if not existing_venue:
        return jsonify({"error": "Venue not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    required_fields = [
        "name",
        "city",
        "capacity_min",
        "capacity_max",
        "base_cost",
        "indoor_outdoor"
    ]

    missing_fields = [field for field in required_fields if data.get(field) in [None, ""]]
    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "missing_fields": missing_fields
        }), 400

    try:
        venue_data = {
            "name": str(data["name"]).strip(),
            "city": str(data["city"]).strip(),
            "locality": str(data.get("locality", "")).strip(),
            "capacity_min": int(data["capacity_min"]),
            "capacity_max": int(data["capacity_max"]),
            "base_cost": float(data["base_cost"]),
            "transit_score": float(data.get("transit_score", 0) or 0),
            "parking_score": float(data.get("parking_score", 0) or 0),
            "indoor_outdoor": str(data["indoor_outdoor"]).strip().lower(),
            "event_types": str(data.get("event_types", "")).strip()
        }
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid numeric value in venue data"}), 400

    if venue_data["capacity_min"] > venue_data["capacity_max"]:
        return jsonify({"error": "capacity_min cannot be greater than capacity_max"}), 400

    update_venue(venue_id, venue_data)
    updated_venue = get_venue_by_id(venue_id)

    return jsonify({
        "message": "Venue updated successfully",
        "venue": updated_venue
    }), 200


@venue_bp.route("/venues/<int:venue_id>", methods=["DELETE"])
def remove_venue(venue_id):
    existing_venue = get_venue_by_id(venue_id)
    if not existing_venue:
        return jsonify({"error": "Venue not found"}), 404

    delete_venue(venue_id)

    return jsonify({
        "message": "Venue deleted successfully",
        "venue_id": venue_id
    }), 200
