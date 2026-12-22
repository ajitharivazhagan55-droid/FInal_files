from flask import Blueprint, jsonify, request
from flask_login import current_user, login_user, logout_user

from ..models.user import User

bp = Blueprint("auth", __name__)


@bp.post("/login")
def login():
    payload = request.get_json()
    username = payload.get("username", "").strip()
    password = payload.get("password", "")
    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    user = User.query.filter_by(username=username).first()
    if user is None or not user.is_active or not user.check_password(password):
        return jsonify({"error": "Invalid username or password"}), 401

    login_user(user)
    return jsonify({"user": user.to_dict()})


@bp.post("/logout")
def logout():
    if not current_user.is_authenticated:
        return jsonify({"error": "Authentication required"}), 401
    logout_user()
    return jsonify({"status": "logged_out"})


@bp.get("/me")
def me():
    if not current_user.is_authenticated:
        return jsonify({"error": "Authentication required"}), 401
    return jsonify({"user": current_user.to_dict()})
