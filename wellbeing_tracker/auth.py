from functools import wraps
from flask import g, jsonify, request, current_app
import jwt


def token_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        authorization = request.headers.get("Authorization")
        parts = authorization.split(" ", 1) if isinstance(authorization, str) else []
        if len(parts) != 2 or parts[0] != "Bearer" or not parts[1]:
            return jsonify({
                "error": {
                    "code": "unauthorized",
                    "message": "Invalid authorization header."
                }
            }), 401
        token = parts[1]
        try:
            payload = jwt.decode(
                    token,
                    current_app.config["JWT_SECRET"],
                    algorithms=["HS256"],
            )
        except jwt.ExpiredSignatureError:
            return jsonify({
                "error": {
                    "code": "unauthorized",
                    "message": "Token has expired, please log in again."
                }
            }), 401
        except jwt.InvalidTokenError:
            return jsonify({
                "error": {
                    "code": "unauthorized",
                    "message": "Invalid token."
                }
            }), 401
        g.current_user_id = int(payload["sub"])
        return view(*args, **kwargs)
    return wrapped
