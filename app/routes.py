from datetime import datetime
@bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html', title='Главная')
@bp.route('/history')
@login_required
def history():
    # Получаем историю голоданий пользователя
    fasting_history = FastingData.query.filter_by(
        user_id=current_user.id
    ).order_by(FastingData.start_time.desc()).all()

    return render_template('history.html',
                           title='История голодания',
                           fasting_history=fasting_history,
                           datetime=datetime)
