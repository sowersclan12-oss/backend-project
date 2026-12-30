from flask import Blueprint, jsonify, request, g
from wellbeing_tracker.models import DailyCheckIn
from wellbeing_tracker.extensions import db
from wellbeing_tracker.auth import token_required
from datetime import datetime
from sqlalchemy import select

check_ins_bp = Blueprint("check_ins", __name__, url_prefix="/check_ins")

@check_ins_bp.post("")
@token_required
def create_check_in():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "error": {
                "code": "invalid_check_in",
                "message": "check_in data is invalid."
            }
        }), 400
    if (
        "happenings" not in data
        or not isinstance(data.get("happenings"), str)
        or not 1 <= len(data.get("happenings")) <= 200
    ):
        return jsonify({
            "error": {
                "code": "invalid_happenings",
                "message": "happenings data is invalid."
            }
        }), 400
    if (
        "emotions" in data
        and data["emotions"] is not None
        and (
            not isinstance(data["emotions"], str)
            or not 1 <= len(data["emotions"]) <= 250
        )
    ):
        return jsonify({
            "error": {
                "code": "invalid_emotions",
                "message": "emotions data is invalid."
            }
        }), 400
    try:
        check_in_date = datetime.strptime(data.get("check_in_date"), "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return jsonify({
            "error": {
                "code": "invalid_check_in",
                "message": "check_in data is invalid."
            }
        }), 400
 
    check_ins = DailyCheckIn(
        user_id=g.current_user_id,
        check_in_date=check_in_date,
        happenings = data.get("happenings"),
        emotions = data.get("emotions"),
    )
    db.session.add(check_ins)
    db.session.commit()
    db.session.refresh(check_ins)
    return jsonify({
            "id": check_ins.id,
            "check_in_date": check_ins.check_in_date.isoformat(),
            "happenings": check_ins.happenings,
            "emotions": check_ins.emotions,
            "created_at": check_ins.created_at.isoformat(),
            "user_id": check_ins.user_id,
    }), 201

@check_ins_bp.get("")
@token_required
def list_check_ins():
    page = request.args.get("page", default=1)
    per_page = request.args.get("per_page", default=10)
    try:
        page = int(page)
        per_page = int(per_page)
    except (TypeError, ValueError):
        return jsonify({
            "error": {
                "code": "invalid_pagination",
                "message": "The request is malformed or fails validation."
            }
        }), 400
    if page < 1 or per_page < 1 or per_page > 50:
        return jsonify({
            "error": {
                "code": "invalid_pagination",
                "message": "Page and per_page minimum is 1, per_page maximum is 50."
            }
        }), 400

    check_ins = (
        select(DailyCheckIn)
        .filter_by(user_id=g.current_user_id)
        .order_by(DailyCheckIn.id.asc())
    )
    pagination = db.paginate(
        check_ins,
        page=page,
        per_page=per_page,
        error_out=False,
    )

    results = []

    for check_in in pagination.items:
        results.append({
            "id": check_in.id,
            "check_in_date": check_in.check_in_date.isoformat(),
            "happenings": check_in.happenings,
            "emotions": check_in.emotions,
            "created_at": check_in.created_at.isoformat(),
            "user_id": check_in.user_id,
        })
    response_data = {
        "items": results,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "pages": pagination.pages,
    }

    return jsonify(response_data), 200


@check_ins_bp.get("/<int:check_in_id>")
@token_required
def get_check_in(check_in_id):
    check_in = DailyCheckIn.query.get(check_in_id)
    if check_in is None:
        return jsonify({
            "error": {
                "code": "check_in_not_found",
                "message": "check_in data not found."
            }
        }), 404
    if check_in.user_id != g.current_user_id:
        return jsonify({
            "error": {
                "code": "check_in_not_found",
                "message": "check_in data not found."
            }
        }), 404
    return jsonify({
        "id": check_in.id,
        "check_in_date": check_in.check_in_date.isoformat(),
        "happenings": check_in.happenings,
        "emotions": check_in.emotions,
        "created_at": check_in.created_at.isoformat(),
        "user_id": check_in.user_id,
    }), 200

@check_ins_bp.patch("/<int:check_in_id>")
@token_required
def update_check_in(check_in_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "error": {
                "code": "invalid_check_in",
                "message": "check_in data is invalid."
            }
        }), 400
    if not data:
        return jsonify({
            "error": {
                "code": "invalid_check_in",
                "message": "check_in data is missing."
            }
        }), 400
    editable_fields = {"check_in_date", "happenings", "emotions"}
    unknown_fields = set(data) - editable_fields
    if unknown_fields:
        return jsonify({
            "error": {
                "code": "invalid_field",
                "message": "invalid check_in field."
            }
        }), 400
    check_in = DailyCheckIn.query.get(check_in_id)
    if check_in is None:
        return jsonify({
            "error": {
                "code": "check_in_not_found",
                "message": "check_in data not found."
            }
        }), 404
    if check_in.user_id != g.current_user_id:
        return jsonify({
            "error": {
                "code": "check_in_not_found",
                "message": "check_in data not found."
            }
        }), 404
    if "check_in_date" in data:
        try:
            check_in_date = datetime.strptime(
                data["check_in_date"], "%Y-%m-%d"
            ).date()
        except (TypeError, ValueError):
            return jsonify({
                "error": {
                    "code": "invalid_check_in",
                    "message": "check_in data is invalid."
                }
            }), 400
    if "happenings" in data:
        if (
            not isinstance(data["happenings"], str)
            or not 1 <= len(data["happenings"]) <= 200
        ):
            return jsonify({
                "error": {
                    "code": "invalid_happenings",
                    "message": "happenings data is invalid."
                }
            }), 400
    if (
        "emotions" in data
        and data["emotions"] is not None
        and (
            not isinstance(data["emotions"], str)
            or not 1 <= len(data["emotions"]) <= 250
        )
    ):
        return jsonify({
            "error": {
                "code": "invalid_emotions",
                "message": "emotions data is invalid."
            }
        }), 400
    if "check_in_date" in data:
        check_in.check_in_date = check_in_date

    if "happenings" in data:
        check_in.happenings = data["happenings"]

    if "emotions" in data:
        check_in.emotions = data["emotions"]
    db.session.commit()
    return jsonify({
            "id": check_in.id,
            "check_in_date": check_in.check_in_date.isoformat(),
            "happenings": check_in.happenings,
            "emotions": check_in.emotions,
            "created_at": check_in.created_at.isoformat(),
            "user_id": check_in.user_id,
        }), 200

@check_ins_bp.delete("/<int:check_in_id>")
@token_required
def delete_check_in(check_in_id):
    check_in = DailyCheckIn.query.get(check_in_id)
    if check_in is None:
        return jsonify({
            "error": {
                "code": "check_in_not_found",
                "message": "check_in data not found."
            }
        }), 404
    if check_in.user_id != g.current_user_id:
        return jsonify({
            "error": {
                "code": "check_in_not_found",
                "message": "check_in data not found."
            }
        }), 404
    db.session.delete(check_in)
    db.session.commit()
    return "", 204
