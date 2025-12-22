from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from flask_migrate import Migrate
from .config import Config

# Initier utvidelser globalt
db = SQLAlchemy()
login_manager = LoginManager()
mail = Mail()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # 🔐 Fiks postgres URI hvis nødvendig
    if app.config["SQLALCHEMY_DATABASE_URI"].startswith("postgres://"):
        app.config["SQLALCHEMY_DATABASE_URI"] = app.config["SQLALCHEMY_DATABASE_URI"].replace("postgres://", "postgresql://")

    # Initialiser utvidelser
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    migrate.init_app(app, db)

    # Flask-Login innstillinger
    login_manager.login_view = 'auth.login'
    login_manager.login_message = "Du må være innlogget for å se denne siden."

    # ✅ Importer og registrer blueprint ETTER at app og db er definert
    from .routes.vitals_routes import vitals_bp
    from .routes.medication_routes import medications_bp
    from .routes.symptoms_routes import symptoms_bp
    from .routes.side_effects_routes import side_effects_bp
    from .routes.overview_routes import overview_bp
    from .auth.routes import auth_bp  # hvis du har denne

    app.register_blueprint(auth_bp)  # hvis aktuelt
    app.register_blueprint(vitals_bp)
    app.register_blueprint(medications_bp)
    app.register_blueprint(symptoms_bp)
    app.register_blueprint(side_effects_bp)
    app.register_blueprint(overview_bp)

    return app
