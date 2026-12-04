from flask import Flask, jsonify

from .db import init_db
from .auth import auth_bp
from .locations import locations_bp
from .sensors import sensors_bp


def create_app() -> Flask:
    app = Flask(__name__)
    init_db()

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(sensors_bp, url_prefix="/api/sensors")
    app.register_blueprint(locations_bp, url_prefix="/api/locations")

    @app.get("/api/health_check")
    def health_check():
        return jsonify({"status": "ok"}), 200

    # CORS: дозволяє клієнту (інший origin) звертатися до API, у т.ч. preflight OPTIONS
    @app.after_request
    def add_cors_headers(resp):
        resp.headers["Access-Control-Allow-Origin"] = "*"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        return resp

    return app
