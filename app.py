"""
Smart Waste Collection & Management Portal - Main Flask Application Entry Point.
"""

import os
from flask import Flask, g, render_template
from flask_wtf.csrf import CSRFError, CSRFProtect
from config import Config
from routes.admin_routes import admin_bp
from routes.auth_routes import auth_bp
from routes.citizen_routes import citizen_bp
from routes.main_routes import main_bp
from routes.worker_routes import worker_bp
from utils.auth_helpers import load_current_user

csrf = CSRFProtect()


def create_app(test_config=None):
    """Application factory that configures Flask, CSRF, Blueprints, and error pages."""
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    # Ensure upload folder exists
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    # Enable global CSRF protection for all POST forms
    csrf.init_app(app)

    # Load authenticated user into flask.g before each request
    @app.before_request
    def before_request():
        load_current_user()

    # Make current_user available across all Jinja2 templates
    @app.context_processor
    def inject_user():
        return {"current_user": getattr(g, "current_user", None)}

    # Register modular Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(citizen_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(worker_bp)

    # Friendly error handlers
    @app.errorhandler(403)
    def forbidden(_err):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(_err):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_error(_err):
        return render_template("errors/500.html"), 500

    @app.errorhandler(CSRFError)
    def handle_csrf_error(err):
        return (
            render_template(
                "errors/403.html",
                message=f"Security token expired or invalid ({err.description}). Please refresh and try again.",
            ),
            400,
        )

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=os.getenv("FLASK_ENV") == "development")
