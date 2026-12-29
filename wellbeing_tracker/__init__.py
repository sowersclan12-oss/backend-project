from flask import Flask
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
    return app
