import os
from flask import Flask
from config import DevelopmentConfig, Config, TestConfig

from app.models import db, Migrate
from app.routers.index import main_bp
from app.routers import  responses_bp, categories_bp, questions_bp


def create_app():
    app = Flask(__name__)

    flask_mode = os.environ.get('FLASK_ENV', 'development')
    config_classes = {
        'development': DevelopmentConfig,
        'production': Config,
        'testing': TestConfig
    }.get(flask_mode, DevelopmentConfig)

    app.config.from_object(config_classes)
    app.config['JSON_AS_ASCII'] = False
    db.init_app(app)

    @app.after_request
    def apply_utf8_charset(response):
        response.headers["Content-Type"] = "application/json; charset=utf-8"
        return response



    migrate = Migrate()
    migrate.init_app(app, db)

    app.register_blueprint(main_bp)
    app.register_blueprint(questions_bp, url_prefix='/questions')
    app.register_blueprint(responses_bp, url_prefix='/responses')
    app.register_blueprint(categories_bp, url_prefix='/categories')

    return app