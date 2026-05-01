from models.db import get_db, row_to_dict


def create_event(data):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO events (
            event_type,
            visibility,
            expected_invitees,
            city,
            preferred_area,
            event_datetime,
            indoor_outdoor,
            ticket_type,
            ticket_price,
            budget_max
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["event_type"],
        data["visibility"],
        data["expected_invitees"],
        data["city"],
        data.get("preferred_area"),
        data["event_datetime"],
        data["indoor_outdoor"],
        data["ticket_type"],
        data.get("ticket_price", 0),
        data.get("budget_max", 0)
    ))

    db.commit()
    return cursor.lastrowid


def get_all_events():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM events ORDER BY created_at DESC")
    rows = cursor.fetchall()

    return [row_to_dict(row) for row in rows]


def get_event_by_id(event_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM events WHERE id = ?", (event_id,))
    row = cursor.fetchone()

    return row_to_dict(row)


def update_event(event_id, data):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE events
        SET event_type = ?,
            visibility = ?,
            expected_invitees = ?,
            city = ?,
            preferred_area = ?,
            event_datetime = ?,
            indoor_outdoor = ?,
            ticket_type = ?,
            ticket_price = ?,
            budget_max = ?
        WHERE id = ?
    """, (
        data["event_type"],
        data["visibility"],
        data["expected_invitees"],
        data["city"],
        data.get("preferred_area"),
        data["event_datetime"],
        data["indoor_outdoor"],
        data["ticket_type"],
        data.get("ticket_price", 0),
        data.get("budget_max", 0),
        event_id
    ))

    db.commit()
    return cursor.rowcount


def delete_event(event_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM events WHERE id = ?", (event_id,))
    db.commit()

    return cursor.rowcount
