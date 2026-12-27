from flask import Blueprint, jsonify, request
from wellbeing_tracker.models import User
from wellbeing_tracker.extensions import db
from werkzeug.security import generate_password_hash

profile_bp = Blueprint("profile", __name__, url_prefix="/profile")
tasks_bp = Blueprint("health", __name__, url_prefix="/health")
user_account_bp = Blueprint("user_account", __name__, url_prefix="/user_account")

@profile_bp.get("")
def profile():
    return "ok"

@tasks_bp.get("")
def health():
    return jsonify({"status": "ok"}), 200

@user_account_bp.post("")
def user_account():
    data = request.get_json(silent=True)
    if (
        not isinstance(data, dict)
        or "username" not in data
        or "password" not in data
        or not isinstance(data.get("username"), str)
        or not isinstance(data.get("password"), str)
        or not 1 <= len(data.get("username")) <= 150
        or not 8 <= len(data.get("password")) <= 128
    ):
        return jsonify({
            "error": {
            "code": "invalid_registration",
            "message": "Registration data is invalid."
            }
        }), 400
    if User.query.filter_by(username=data["username"]).first():
        return jsonify({
            "error": {
            "code": "username_unavailable",
            "message": "That username cannot be used."
            }
        }), 409
    password_hash = generate_password_hash(data["password"])
    user = User(
        username=data["username"],
        password_hash=password_hash,
    )
    db.session.add(user)
    db.session.commit()
    db.session.refresh(user)
    return jsonify({
        "id": user.id,
        "username": user.username,
        "created_at": user.created_at.isoformat()
    }), 201
