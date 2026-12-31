from flask import Flask, jsonify
from wellbeing_tracker.extensions import db, migrate
from wellbeing_tracker.blueprints import profile_bp, tasks_bp, user_account_bp
from wellbeing_tracker.config import config
from wellbeing_tracker.models import User
from wellbeing_tracker.daily_check_ins import check_ins_bp

def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(profile_bp)
    app.register_blueprint(tasks_bp)
    app.register_blueprint(user_account_bp)
    app.register_blueprint(check_ins_bp)

    @app.errorhandler(404)
    def handle_not_found(error):
        return jsonify({
            "error": {
                "code": "not_found",
                "message": "The requested resource was not found."
            }
        }), 404

    @app.errorhandler(400)
    def handle_bad_request(error):
        return jsonify({
            "error": {
                "code": "bad_request",
                "message": "The request is malformed or fails validation."
            }
        }), 400

    @app.errorhandler(401)
    def handle_unauthorized(error):
        return jsonify({
            "error": {
                "code": "unauthorized",
                "message": "Authentication is missing or invalid."
            }
        }), 401

    @app.errorhandler(403)
    def handle_forbidden(error):
        return jsonify({
            "error": {
                "code": "forbidden",
                "message": "The user is authenticated but lacks permission."
            }
        }), 403

    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        return jsonify({
            "error": {
                "code": "method_not_allowed",
                "message": "The URL exists, but that HTTP method is not supported."
            }
        }), 405

    @app.errorhandler(500)
    def handle_internal_server_error(error):
        return jsonify({
            "error": {
                "code": "internal_server_error",
                "message": "An unexpected server-side failure occurred."
            }
        }), 500

    return app
app = create_app("development")