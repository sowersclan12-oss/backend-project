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
    daily_check_ins = db.relationship("DailyCheckIn", back_populates="user")

class DailyCheckIn(db.Model):
    __tablename__ = "daily_check_ins"
    __table_args__ = (
        db.UniqueConstraint("user_id", "check_in_date"),
    )

    id = db.Column(db.Integer, primary_key=True)
    check_in_date = db.Column(db.Date, nullable=False)
    happenings = db.Column(db.String(200), nullable=False)
    emotions = db.Column(db.String(250), nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=current_utc_time)
    user = db.relationship("User", back_populates="daily_check_ins")
    