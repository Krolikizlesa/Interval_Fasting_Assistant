from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
import os

# Создаем экземпляры расширений
db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()

def create_app():
    """Фабрика приложений для создания экземпляра Flask приложения"""
    # Создаем экземпляр Flask
    app = Flask(__name__)

    # Конфигурация приложения
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or 'dev-secret-key'  # Замените на реальный секретный ключ
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(
        os.path.abspath(os.path.dirname(__file__)), 'fasting.db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Инициализируем расширения с приложением
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    # Настраиваем страницу входа для Flask-Login
    login_manager.login_view = 'auth.login'

    # Регистрируем блюпринты
    from app.routes import main as main_blueprint
    app.register_blueprint(main_blueprint)

    # Импортируем и регистрируем блюпринт аутентификации
    from app.auth import auth as auth_blueprint
    app.register_blueprint(auth_blueprint, url_prefix='/auth')

    # Создаем таблицы в базе данных (если их нет)
    with app.app_context():
        db.create_all()

    return app