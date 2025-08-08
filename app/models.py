from datetime import datetime, timezone
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import CheckConstraint

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    gender = db.Column(
        db.String(10),
        nullable=False,
        info={'check_constraint': CheckConstraint("gender IN ('male', 'female')")}
    )
    birth_date = db.Column(db.DateTime, nullable=False)
    height = db.Column(
        db.Float,
        nullable=False,
        info={'check_constraint': CheckConstraint("height > 0 AND height < 300")}
    )  # in cm

    # Relationships
    fasting_data = db.relationship('FastingData', backref='user', lazy='dynamic')
    health_data = db.relationship('HealthData', backref='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def calculate_age(self):
        today = datetime.now(timezone.utc)
        age = today.year - self.birth_date.year
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1
        return age

    def __repr__(self):
        return f'<User {self.username}>'

    @property
    def last_fasting(self):
        return self.fasting_data.order_by(FastingData.start_time.desc()).first()

    @property
    def last_health(self):
        return self.health_data.order_by(HealthData.timestamp.desc()).first()

class FastingData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    start_time = db.Column(db.DateTime, index=True, default=lambda: datetime.now(timezone.utc))
    end_time = db.Column(db.DateTime, index=True)
    protocol = db.Column(db.String(50), nullable=False)  # e.g., '16/8'
    hydration_reminder = db.Column(db.Boolean, default=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def hours_fasted(self):
        now = datetime.now(timezone.utc)
        if self.start_time > now:
            return 0.0

        if self.end_time:
            duration = self.end_time - self.start_time
        else:
            duration = now - self.start_time

        return round(duration.total_seconds() / 3600, 1)

    def __repr__(self):
        return f'<FastingData {self.id} {self.start_time}>'

class HealthData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, index=True, default=lambda: datetime.now(timezone.utc))
    weight = db.Column(
        db.Float,
        nullable=False,
        info={'check_constraint': CheckConstraint("weight > 0 AND weight < 500")}
    )  # current weight
    blood_pressure_sys = db.Column(db.Integer)  # systolic
    blood_pressure_dia = db.Column(db.Integer)  # diastolic
    temperature = db.Column(
        db.Float,
        info={'check_constraint': CheckConstraint("temperature > 30 AND temperature < 45")}
    )
    steps = db.Column(
        db.Integer,
        info={'check_constraint': CheckConstraint("steps >= 0")}
    )
    well_being = db.Column(db.String(20))  # excellent/good/fair/poor
    symptoms = db.Column(db.String(200))  # comma-separated symptoms
    urine_color = db.Column(db.String(20))  # color of urine
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def get_blood_pressure(self):
        return f"{self.blood_pressure_sys}/{self.blood_pressure_dia}"

    def calculate_bmi(self, user_height):
        """Рассчитывает ИМТ на основе роста пользователя и текущего веса"""
        return self.weight / ((user_height / 100) ** 2)

    def get_bmi_category(self, user_height):
        bmi = self.calculate_bmi(user_height)
        if bmi < 18.5:
            return "underweight"
        elif bmi < 25:
            return "normal"
        elif bmi < 30:
            return "overweight"
        else:
            return "obese"

    def __repr__(self):
        return f'<HealthData {self.id} {self.timestamp}>'

# Required for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
