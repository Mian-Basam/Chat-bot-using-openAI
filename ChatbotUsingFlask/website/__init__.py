import os
import secrets
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
DB_PATH = Path(__file__).parent / "database.db"


def create_app(config=None):
    load_dotenv()
    app = Flask(__name__)
    app.config.update(
        # Without SECRET_KEY in the environment, chats reset when the app restarts.
        SECRET_KEY=os.getenv("SECRET_KEY") or secrets.token_hex(32),
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{DB_PATH}",
        SESSION_COOKIE_SAMESITE="Lax",
    )
    app.config.update(config or {})

    db.init_app(app)

    from .routes import routes
    app.register_blueprint(routes)

    with app.app_context():
        db.create_all()

    return app
