from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, DateField, FloatField, IntegerField, SelectField, BooleanField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError
from app.models import User

class RegistrationForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    password2 = PasswordField('Повторите пароль', validators=[DataRequired(), EqualTo('password')])
    gender = SelectField('Пол', choices=[('male', 'Мужской'), ('female', 'Женский')], validators=[DataRequired()])
    birth_date = DateField('Дата рождения', format='%Y-%m-%d', validators=[DataRequired()])
    height = FloatField('Рост (см)', validators=[DataRequired()])
    submit = SubmitField('Зарегистрироваться')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Это имя пользователя уже занято.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Этот email уже используется.')

class LoginForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')

class ProfileForm(FlaskForm):
    gender = SelectField('Пол', choices=[('male', 'Мужской'), ('female', 'Женский')], validators=[DataRequired()])
    birth_date = DateField('Дата рождения', format='%Y-%m-%d', validators=[DataRequired()])
    height = FloatField('Рост (см)', validators=[DataRequired()])
    submit = SubmitField('Обновить')

class FastingForm(FlaskForm):
    protocol = SelectField('Протокол', choices=[
        ('12/12', '12/12 - Начальный'),
        ('16/8', '16/8 - Средний'),
        ('18/6', '18/6 - Продвинутый'),
        ('20/4', '20/4 - Эксперт'),
        ('24/0', '24 - Голодание')
    ], validators=[DataRequired()])
    hydration_reminder = BooleanField('Напоминания о питье')
    submit = SubmitField('Начать голодание')

class HealthForm(FlaskForm):
    weight = FloatField('Вес (кг)', validators=[DataRequired()])
    blood_pressure_sys = IntegerField('Систолическое давление')
    blood_pressure_dia = IntegerField('Диастолическое давление')
    temperature = FloatField('Температура тела (°C)')
    steps = IntegerField('Шаги за день')
    well_being = SelectField('Самочувствие', choices=[
        ('excellent', 'Отличное'),
        ('good', 'Хорошее'),
        ('fair', 'Удовлетворительное'),
        ('poor', 'Плохое')
    ])
    symptoms = StringField('Симптомы (через запятую)')
    urine_color = SelectField('Цвет мочи', choices=[
        ('pale', 'Бледно-желтый - норма'),
        ('clear', 'Прозрачный - возможна гипергидратация'),
        ('yellow', 'Желтый - норма'),
        ('amber', 'Янтарный - недостаток воды'),
        ('brown', 'Коричневый - требуется консультация врача')
    ])
    submit = SubmitField('Сохранить данные')