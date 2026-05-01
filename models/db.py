import sqlite3
from pathlib import Path
from flask import current_app, g


def get_db():
    if "db" not in g:
        db_path = current_app.config["DATABASE"]
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)

        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row

    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def row_to_dict(row):
    if row is None:
        return None
    return dict(row)


def init_db(app):
    app.teardown_appcontext(close_db)

    with app.app_context():
        db = get_db()
        cursor = db.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS venues (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                locality TEXT,
                capacity_min INTEGER NOT NULL,
                capacity_max INTEGER NOT NULL,
                base_cost REAL NOT NULL,
                transit_score REAL DEFAULT 0,
                parking_score REAL DEFAULT 0,
                indoor_outdoor TEXT NOT NULL,
                event_types TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                visibility TEXT NOT NULL,
                expected_invitees INTEGER NOT NULL,
                city TEXT NOT NULL,
                preferred_area TEXT,
                event_datetime TEXT NOT NULL,
                indoor_outdoor TEXT NOT NULL,
                ticket_type TEXT NOT NULL,
                ticket_price REAL DEFAULT 0,
                budget_max REAL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id INTEGER NOT NULL,
                predicted_low INTEGER NOT NULL,
                predicted_expected INTEGER NOT NULL,
                predicted_high INTEGER NOT NULL,
                confidence TEXT DEFAULT 'medium',
                recommended_venues TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (event_id) REFERENCES events (id)
            )
        """)

        db.commit()
