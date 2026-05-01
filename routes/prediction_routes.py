from flask import Blueprint, request, jsonify

from models.event_model import create_event, get_event_by_id
from models.prediction_model import save_prediction, get_predictions_by_event_id
from services.attendance_service import calculate_attendance
from services.recommendation_service import recommend_venues
from utils.validators import validate_prediction_payload


prediction_bp = Blueprint("prediction_bp", __name__)


@prediction_bp.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    is_valid, result = validate_prediction_payload(data)
    if not is_valid:
        return jsonify(result), 400

    event_data = result

    event_id = create_event(event_data)

    prediction_result = calculate_attendance(
        expected_invitees=event_data["expected_invitees"],
        visibility=event_data["visibility"],
        ticket_type=event_data["ticket_type"],
        ticket_price=event_data["ticket_price"]
    )

    recommended_venues = recommend_venues(
        event_data=event_data,
        predicted_expected=prediction_result["predicted_expected"],
        predicted_high=prediction_result["predicted_high"]
    )

    prediction_id = save_prediction({
        "event_id": event_id,
        "predicted_low": prediction_result["predicted_low"],
        "predicted_expected": prediction_result["predicted_expected"],
        "predicted_high": prediction_result["predicted_high"],
        "confidence": prediction_result["confidence"],
        "recommended_venues": recommended_venues
    })

    return jsonify({
        "message": "Prediction created successfully",
        "event_id": event_id,
        "prediction_id": prediction_id,
        "prediction": prediction_result,
        "recommended_venues": recommended_venues
    }), 201


@prediction_bp.route("/predictions/<int:event_id>", methods=["GET"])
def get_event_predictions(event_id):
    event = get_event_by_id(event_id)
    if not event:
        return jsonify({"error": "Event not found"}), 404

    predictions = get_predictions_by_event_id(event_id)

    return jsonify({
        "event": event,
        "predictions": predictions
    }), 200
