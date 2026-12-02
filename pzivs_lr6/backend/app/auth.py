import sqlite3

from flask import Blueprint, jsonify, request
from pydantic import ValidationError

from .db import get_connection
from .schemas import AuthRequest
from .security import generate_salt, hash_password, verify_password

auth_bp = Blueprint("auth", __name__)


def _parse_body():
    """Повертає (AuthRequest, None) або (None, відповідь з помилкою)."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None, (jsonify({"status": "error", "message": "Очікується JSON-об'єкт"}), 400)
    try:
        return AuthRequest(**data), None
    except ValidationError as e:
        errors = [{"field": ".".join(map(str, err["loc"])), "message": err["msg"]} for err in e.errors()]
        return None, (jsonify({"status": "error", "message": "Помилка валідації", "errors": errors}), 422)


@auth_bp.post("/registration")
def registration():
    body, err = _parse_body()
    if err:
        return err

    salt = generate_salt()
    pwd_hash = hash_password(body.password, salt)

    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO users (login, password, salt) VALUES (?, ?, ?)",
            (body.login, pwd_hash, salt),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return jsonify({"status": "error", "message": "Користувач з таким логіном уже існує"}), 409
    finally:
        conn.close()

    return jsonify({"status": "ok"}), 201


@auth_bp.post("/login")
def login():
    body, err = _parse_body()
    if err:
        return err

    conn = get_connection()
    row = conn.execute(
        "SELECT password, salt FROM users WHERE login = ?", (body.login,)
    ).fetchone()
    conn.close()

    # однакова відповідь для "немає користувача" і "невірний пароль"
    if row is None or not verify_password(body.password, row["salt"], row["password"]):
        return jsonify({"status": "error", "message": "Невірний логін або пароль"}), 401

    return jsonify({"status": "ok"}), 200
