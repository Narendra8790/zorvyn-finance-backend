from flask import Flask
from .models import db

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    db.init_app(app)

    from .routes_auth import auth_bp
    from .routes_records import records_bp
    from .routes_dashboard import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(records_bp)
    app.register_blueprint(dashboard_bp)

    return app
