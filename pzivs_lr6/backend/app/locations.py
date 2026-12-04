from flask import Blueprint, jsonify

from .repository.locations import location_all

locations_bp = Blueprint("locations", __name__)


@locations_bp.get("/all")
def all_locations():
    locations = location_all()
    return jsonify({"data": locations}), 200
