from datetime import datetime

from flask import Blueprint, jsonify, request

from .repository.sensors import (
    sensors_all,
    sensors_by_location,
    get_all_measurements_by_sensor,
    get_measurement_by_sensor_from_to,
)

sensors_bp = Blueprint("sensors", __name__)

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def _error(message, code=400):
    return jsonify({"status": "error", "message": message}), code


def _valid_datetime(value):
    try:
        datetime.strptime(value, DATETIME_FORMAT)
        return True
    except (TypeError, ValueError):
        return False


@sensors_bp.get("/all")
def all_sensors():
    sensors = sensors_all()
    return jsonify({"data": sensors}), 200


@sensors_bp.get("/all/location/<int:location_id>")
def all_sensors_by_location(location_id):
    sensors = sensors_by_location(location_id)
    return jsonify({"data": sensors}), 200


@sensors_bp.get("/sensor")
def measurement_by_sensor_from_to():
    # query-параметри: ?sensor_id=1&time_from=YYYY-MM-DD HH:MM:SS&time_to=YYYY-MM-DD HH:MM:SS
    sensor_id = request.args.get("sensor_id", type=int)
    time_from = request.args.get("time_from")
    time_to = request.args.get("time_to")

    if sensor_id is None:
        return _error("Параметр sensor_id обов'язковий і має бути цілим числом")
    if not _valid_datetime(time_from) or not _valid_datetime(time_to):
        return _error("Параметри time_from і time_to обов'язкові, формат: YYYY-MM-DD HH:MM:SS")
    if time_from > time_to:
        return _error("time_from не може бути пізніше за time_to")

    sensor_info = get_measurement_by_sensor_from_to(sensor_id, time_from, time_to)
    return jsonify({"data": sensor_info}), 200


@sensors_bp.get("/sensor/<int:sensor_id>")
def measurements_by_sensor(sensor_id):
    measurements_sensor = get_all_measurements_by_sensor(sensor_id)
    if not measurements_sensor:
        return jsonify({"error": "No measurements for this sensor"}), 404
    return jsonify({"data": measurements_sensor}), 200
