from datetime import datetime, timezone
from wellbeing_tracker.extensions import db

def current_utc_time():
    return datetime.now(timezone.utc)

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(
        db.String(150),
        unique=True,
        nullable=False,
    )
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=current_utc_time)
