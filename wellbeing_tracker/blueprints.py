from flask import Blueprint, current_app, jsonify, request, g
from wellbeing_tracker.models import User
from wellbeing_tracker.extensions import db
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta, timezone
import jwt
from wellbeing_tracker.auth import token_required

profile_bp = Blueprint("profile", __name__, url_prefix="/profile")
tasks_bp = Blueprint("health", __name__, url_prefix="/health")
user_account_bp = Blueprint("user_account", __name__, url_prefix="/user_account")


@profile_bp.get("")
@token_required
def profile():
    current_user_id = g.current_user_id
    user = User.query.get(current_user_id)
    if user is None:
        return jsonify({
            "error": {
                "code": "not_found",
                "message": "Profile not found."
            }
        }), 404
    return jsonify({
        "id": user.id,
        "username": user.username,
        "created_at": user.created_at.isoformat()
    }), 200

@profile_bp.patch("")
@token_required
def update_profile():
    current_user_id = g.current_user_id
    user = User.query.get(current_user_id)
    if user is None:
        return jsonify({
            "error": {
                "code": "not_found",
                "message": "Profile not found."
            }
        }), 404
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "error": {
                "code": "bad_request",
                "message": "Invalid request."
            }
        }), 400
    allowed_fields = {"username"}
    submitted_fields = set(data)
    if (
        submitted_fields != allowed_fields
        or not isinstance(data["username"], str)
        or not 1 <= len(data["username"]) <= 150
    ):
        return jsonify({
            "error": {
                "code": "bad_request",
                "message": "Invalid request."
            }
        }), 400
    existing_user = User.query.filter(
        User.username == data["username"],
        User.id != current_user_id,
    ).first()

    if existing_user is not None:
        return jsonify({
            "error": {
                "code": "username_unavailable",
                "message": "That username cannot be used.",
            }
        }), 409
    user.username = data["username"]
    db.session.add(user)
    db.session.commit()
    db.session.refresh(user)
    return jsonify({
            "id": user.id,
            "username": user.username,
            "created_at": user.created_at.isoformat()
    }), 200

@profile_bp.get("/admin_status")
@token_required
def admin_status():
    current_user_id = g.current_user_id
    user = User.query.get(current_user_id)
    if user is None:
        return jsonify({
            "error": {
                "code": "not_found",
                "message": "User not found."
            }
        }), 404

    if user.role != "admin":
        return jsonify({
            "error": {
                "code": "forbidden",
                "message": "Admin access required."
            }
        }), 403
    return jsonify({"status": "ok"}), 200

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
        or not 1 <= len(data.get("username")) <= 150 # type: ignore
        or not 8 <= len(data.get("password")) <= 128 # type: ignore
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
        username=data["username"], # type: ignore
        password_hash=password_hash, # type: ignore
    )
    db.session.add(user)
    db.session.commit()
    db.session.refresh(user)
    return jsonify({
        "id": user.id,
        "username": user.username,
        "created_at": user.created_at.isoformat()
    }), 201

@user_account_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username).first()

    if user is None or not user.check_password(password):
        return jsonify({
            "error": {
                "code": "invalid_credentials",
                "message": "Invalid username or password.",
            }
        }), 401

    expires_at = datetime.now(timezone.utc) + timedelta(
        seconds=current_app.config["JWT_TOKEN_LIFETIME_SECONDS"]
    )

    token = jwt.encode(
        {
            "sub": str(user.id),
            "role": user.role,
            "exp": expires_at,
        },
        current_app.config["JWT_SECRET"],
        algorithm="HS256",
    )

    return jsonify({"token": token}), 200