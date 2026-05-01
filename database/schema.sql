PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS predictions;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS venues;

CREATE TABLE venues (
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
);

CREATE TABLE events (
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
);

CREATE TABLE predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    predicted_low INTEGER NOT NULL,
    predicted_expected INTEGER NOT NULL,
    predicted_high INTEGER NOT NULL,
    confidence TEXT DEFAULT 'medium',
    recommended_venues TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
);

CREATE INDEX idx_venues_city ON venues(city);
CREATE INDEX idx_events_city ON events(city);
CREATE INDEX idx_predictions_event_id ON predictions(event_id);
