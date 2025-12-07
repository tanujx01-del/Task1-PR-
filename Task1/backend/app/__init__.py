from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name="development"):
    app = Flask(__name__)

    if config_name == "testing":
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        app.config["TESTING"] = True
    else:
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"

    db.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        from app.models.task import Task
        from app.models.comment import Comment

        db.create_all()

    from app.blueprints.comments import comments_bp
    from app.blueprints.home import home_bp
    
    app.register_blueprint(comments_bp)
    app.register_blueprint(home_bp)

    return app
