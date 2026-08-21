from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
import os

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)

    # =========================
    # BASE PATHS
    # =========================
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    # Create instance folder (IMPORTANT)
    app.instance_path = os.path.join(BASE_DIR, "instance")
    os.makedirs(app.instance_path, exist_ok=True)

    # =========================
    # CONFIG
    # =========================
    app.config['SECRET_KEY'] = 'your-secret-key'

    # FIXED DATABASE PATH (IMPORTANT)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # =========================
    # UPLOADS
    # =========================
    app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, "static", "uploads")
    app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

    app.config['ALLOWED_EXTENSIONS'] = {
        "png", "jpg", "jpeg",
        "mp4",
        "pdf", "docx", "xlsx"
    }

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # =========================
    # INIT EXTENSIONS
    # =========================
    db.init_app(app)
    migrate.init_app(app, db)

    # =========================
    # BLUEPRINTS
    # =========================
    from .views import views
    from .auth import auth

    app.register_blueprint(views)
    app.register_blueprint(auth)

    # =========================
    # MODELS IMPORT (IMPORTANT)
    # =========================
    from .models import User, Case, Solution

    # =========================
    # LOGIN MANAGER
    # =========================
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    return app