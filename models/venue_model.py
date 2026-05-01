from models.db import get_db, row_to_dict


def create_venue(data):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO venues (
            name,
            city,
            locality,
            capacity_min,
            capacity_max,
            base_cost,
            transit_score,
            parking_score,
            indoor_outdoor,
            event_types
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["name"],
        data["city"],
        data.get("locality"),
        data["capacity_min"],
        data["capacity_max"],
        data["base_cost"],
        data.get("transit_score", 0),
        data.get("parking_score", 0),
        data["indoor_outdoor"],
        data.get("event_types", "")
    ))

    db.commit()
    return cursor.lastrowid


def get_all_venues():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM venues ORDER BY name ASC")
    rows = cursor.fetchall()

    return [row_to_dict(row) for row in rows]


def get_venue_by_id(venue_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM venues WHERE id = ?", (venue_id,))
    row = cursor.fetchone()

    return row_to_dict(row)


def get_venues_by_city(city):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT * FROM venues
        WHERE city = ?
        ORDER BY name ASC
    """, (city,))
    rows = cursor.fetchall()

    return [row_to_dict(row) for row in rows]


def get_filtered_venues(city=None, required_capacity=None, budget_max=None, indoor_outdoor=None):
    db = get_db()
    cursor = db.cursor()

    query = "SELECT * FROM venues WHERE 1=1"
    params = []

    if city:
        query += " AND city = ?"
        params.append(city)

    if required_capacity is not None:
        query += " AND capacity_max >= ?"
        params.append(required_capacity)

    if budget_max is not None:
        query += " AND base_cost <= ?"
        params.append(budget_max)

    if indoor_outdoor:
        query += " AND indoor_outdoor = ?"
        params.append(indoor_outdoor)

    query += " ORDER BY base_cost ASC"

    cursor.execute(query, tuple(params))
    rows = cursor.fetchall()

    return [row_to_dict(row) for row in rows]


def update_venue(venue_id, data):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE venues
        SET name = ?,
            city = ?,
            locality = ?,
            capacity_min = ?,
            capacity_max = ?,
            base_cost = ?,
            transit_score = ?,
            parking_score = ?,
            indoor_outdoor = ?,
            event_types = ?
        WHERE id = ?
    """, (
        data["name"],
        data["city"],
        data.get("locality"),
        data["capacity_min"],
        data["capacity_max"],
        data["base_cost"],
        data.get("transit_score", 0),
        data.get("parking_score", 0),
        data["indoor_outdoor"],
        data.get("event_types", ""),
        venue_id
    ))

    db.commit()
    return cursor.rowcount


def delete_venue(venue_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM venues WHERE id = ?", (venue_id,))
    db.commit()

    return cursor.rowcount
