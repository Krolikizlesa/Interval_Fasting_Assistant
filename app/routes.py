from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user, login_required
from app.models import FastingData
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html', title='Главная')

@bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', title='Панель управления')

@bp.route('/history')
@login_required
def history():
    fasting_history = FastingData.query.filter_by(
        user_id=current_user.id
    ).order_by(FastingData.start_time.desc()).all()

    return render_template('history.html',
                           title='История голодания',
                           fasting_history=fasting_history,
                           datetime=datetime)

@bp.route('/fasting')
@login_required
def fasting():
    return render_template('fasting.html', title='Текущее голодание')

@bp.route('/health')
@login_required
def health():
    return render_template('health.html', title='Здоровье')

@bp.route('/profile')
@login_required
def profile():
    return render_template('profile.html', title='Профиль')
