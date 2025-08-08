from datetime import datetime
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    email = db.Column(db.String(120), index=True, unique=True)
    password_hash = db.Column(db.String(128))
    gender = db.Column(db.String(10), nullable=False)  # 'male' or 'female'
    birth_date = db.Column(db.DateTime, nullable=False)
    height = db.Column(db.Float, nullable=False)  # in cm

    # Relationships
    fasting_data = db.relationship('FastingData', backref='user', lazy='dynamic')
    health_data = db.relationship('HealthData', backref='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def calculate_age(self):
        today = datetime.today()
        return today.year - self.birth_date.year - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))

    def calculate_bmi(self, weight):
        return weight / ((self.height / 100) ** 2)

    def get_bmi_category(self, bmi):
        if bmi < 18.5: return "underweight"
        elif bmi < 25: return "normal"
        elif bmi < 30: return "overweight"
        else: return "obese"

class FastingData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    start_time = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    end_time = db.Column(db.DateTime, index=True)
    protocol = db.Column(db.String(50), nullable=False)  # e.g., '16/8'
    hydration_reminder = db.Column(db.Boolean, default=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def hours_fasted(self):
        return (datetime.utcnow() - self.start_time).total_seconds() / 3600

class HealthData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    weight = db.Column(db.Float, nullable=False)  # current weight
    blood_pressure_sys = db.Column(db.Integer)  # systolic
    blood_pressure_dia = db.Column(db.Integer)  # diastolic
    temperature = db.Column(db.Float)
    steps = db.Column(db.Integer)
    well_being = db.Column(db.String(20))  # excellent/good/fair/poor
    symptoms = db.Column(db.String(200))  # comma-separated symptoms
    urine_color = db.Column(db.String(20))  # color of urine
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def get_blood_pressure(self):
        return f"{self.blood_pressure_sys}/{self.blood_pressure_dia}"

# Required for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))