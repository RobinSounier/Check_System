from pathlib import Path
from flask import Flask #framwork web principal
from config import Config
from .routes.api import api_blueprint
from .routes.web import web_blueprint

BASE_DIR = Path(__file__).resolve().parent.parent


TEMPLATES_DIR = BASE_DIR / 'templates'
STATIC_DIR = BASE_DIR / 'static'

def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder=str(TEMPLATES_DIR),
        static_folder=str(STATIC_DIR),
    )
    app.config.from_object(Config)

    app.register_blueprint(api_blueprint)
    app.register_blueprint(web_blueprint)


    return app



