from ..db import get_connection


def location_all():
    conn = get_connection()
    try:
        cur = conn.execute("SELECT * FROM locations ORDER BY id ASC")
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()
