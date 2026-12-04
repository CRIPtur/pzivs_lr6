from ..db import get_connection


def sensors_all():
    conn = get_connection()
    try:
        cur = conn.execute("SELECT * FROM sensors ORDER BY code ASC")
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()


def sensors_by_location(location_id):
    conn = get_connection()
    try:
        cur = conn.execute(
            """
            SELECT *
            FROM sensors
            WHERE location_id = ?
            ORDER BY code ASC
            """,
            (location_id,),
        )
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()


def get_all_measurements_by_sensor(sensor_id):
    """Усі моменти часу вимірювань сенсора (тільки ts)."""
    conn = get_connection()
    try:
        cur = conn.execute(
            """
            SELECT ts
            FROM readings
            WHERE sensor_id = ?
            ORDER BY ts ASC
            """,
            (sensor_id,),
        )
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()


def get_measurement_by_sensor_from_to(sensor_id, time_from, time_to):
    """Вимірювання сенсора в інтервалі [time_from, time_to]."""
    conn = get_connection()
    try:
        cur = conn.execute(
            """
            SELECT *
            FROM readings
            WHERE sensor_id = ?
              AND ts BETWEEN ? AND ?
            ORDER BY ts ASC
            """,
            (sensor_id, time_from, time_to),
        )
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()
