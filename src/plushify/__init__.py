import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, render_template

from .extensions import csrf, db, login_manager, migrate

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def create_app(config: dict | None = None) -> Flask:
    load_dotenv()
    app = Flask(__name__, instance_path=str(PROJECT_ROOT / "instance"))
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY"),
        SQLALCHEMY_DATABASE_URI=os.environ.get(
            "DATABASE_URL", "sqlite:///adopta.db"),
    )
    if config:
        app.config.update(config)
    if not app.config["SECRET_KEY"]:
        raise RuntimeError(
            "SECRET_KEY no está definida. Copia .env.example a .env y complétalo.")

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.index"
    login_manager.login_message = "Debes iniciar sesión para ver esta página."
    login_manager.login_message_category = "error"

    from . import auth, models, plush

    app.register_blueprint(auth.bp)
    app.register_blueprint(plush.bp)

    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("error.html", code=403, message="No tienes permiso para esto."), 403

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("error.html", code=404, message="Página no encontrada."), 404

    return app


def main() -> None:
    create_app().run(debug=os.environ.get("FLASK_DEBUG") == "1")
