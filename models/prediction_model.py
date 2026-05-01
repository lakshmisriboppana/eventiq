import json
from models.db import get_db, row_to_dict


def save_prediction(data):
    db = get_db()
    cursor = db.cursor()

    recommended_venues = data.get("recommended_venues", [])
    recommended_venues_json = json.dumps(recommended_venues)

    cursor.execute("""
        INSERT INTO predictions (
            event_id,
            predicted_low,
            predicted_expected,
            predicted_high,
            confidence,
            recommended_venues
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["event_id"],
        data["predicted_low"],
        data["predicted_expected"],
        data["predicted_high"],
        data.get("confidence", "medium"),
        recommended_venues_json
    ))

    db.commit()
    return cursor.lastrowid


def get_all_predictions():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM predictions ORDER BY created_at DESC")
    rows = cursor.fetchall()

    predictions = []
    for row in rows:
        item = row_to_dict(row)
        item["recommended_venues"] = json.loads(item["recommended_venues"]) if item["recommended_venues"] else []
        predictions.append(item)

    return predictions


def get_prediction_by_id(prediction_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM predictions WHERE id = ?", (prediction_id,))
    row = cursor.fetchone()

    if row is None:
        return None

    item = row_to_dict(row)
    item["recommended_venues"] = json.loads(item["recommended_venues"]) if item["recommended_venues"] else []
    return item


def get_predictions_by_event_id(event_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT * FROM predictions
        WHERE event_id = ?
        ORDER BY created_at DESC
    """, (event_id,))
    rows = cursor.fetchall()

    predictions = []
    for row in rows:
        item = row_to_dict(row)
        item["recommended_venues"] = json.loads(item["recommended_venues"]) if item["recommended_venues"] else []
        predictions.append(item)

    return predictions


def delete_prediction(prediction_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM predictions WHERE id = ?", (prediction_id,))
    db.commit()

    return cursor.rowcount
