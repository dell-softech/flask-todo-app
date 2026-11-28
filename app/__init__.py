
from flask import Flask


def create_app(config_class=None):
    app = Flask(__name__)

    if config_class is None:
        from app.config import Config
        config_class = Config

    app.config.from_object(config_class)

    from app.routes import main
    app.register_blueprint(main)

    return app
