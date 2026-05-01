from flask import Flask, render_template, jsonify
from flask_cors import CORS

from config import Config

# Route blueprints
from routes.prediction_routes import prediction_bp
from routes.venue_routes import venue_bp
from routes.event_routes import event_bp

# Database init
from models.db import init_db


def create_app():
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static"
    )

    app.config.from_object(Config)
    app.config["DATABASE"] = str(app.config["DATABASE_PATH"])

    # Make sure database folder exists
    app.config["DATABASE_DIR"].mkdir(parents=True, exist_ok=True)

    # Enable CORS if frontend is served separately
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize DB
    init_db(app)

    # Register routes
    app.register_blueprint(prediction_bp, url_prefix="/api")
    app.register_blueprint(venue_bp, url_prefix="/api")
    app.register_blueprint(event_bp, url_prefix="/api")

    # Landing page
    @app.route("/")
    def index():
        return render_template("index.html")

    # Prediction form page
    @app.route("/predict")
    def predict_page():
        return render_template("predict.html")

    # Health check
    @app.route("/health")
    def health():
        return jsonify({
            "status": "ok",
            "message": "EventIQ Flask backend is running"
        })

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=app.config["DEBUG"]
    )
