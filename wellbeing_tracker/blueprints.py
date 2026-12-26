from flask import Blueprint, jsonify

profile_bp = Blueprint("profile", __name__, url_prefix="/profile")
tasks_bp = Blueprint("health", __name__, url_prefix="/health")

@profile_bp.get("")
def profile():
    return "ok"

@tasks_bp.get("")
def health():
    return jsonify({"status": "ok"}), 200
