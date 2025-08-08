from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
import os

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()

def create_app():
    app = Flask(__name__)

    # Конфигурация
    app.config['WTF_CSRF_ENABLED'] = False  # Только для тестирования!
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(
        os.path.abspath(os.path.dirname(__file__)), 'fasting.db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Инициализация расширений
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    # Страница входа
    login_manager.login_view = 'auth.login'

    # Регистрация блюпринтов
    from app.routes import bp as main_blueprint
    app.register_blueprint(main_blueprint)

    from app.auth.routes import bp as auth_blueprint
    app.register_blueprint(auth_blueprint, url_prefix='/auth')

    # Создание таблиц
    with app.app_context():
        db.create_all()

    return app
