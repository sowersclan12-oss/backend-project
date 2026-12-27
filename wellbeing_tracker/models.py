from datetime import datetime, timezone
from wellbeing_tracker.extensions import db
from werkzeug.security import check_password_hash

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
    def check_password(self, candidate_password):
        return check_password_hash(self.password_hash, candidate_password)
    role = db.Column(db.String(50), nullable=False, default="user")
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=current_utc_time)
