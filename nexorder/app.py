"""
app.py
======
NexOrder — Advanced E-Commerce & Logistics Engine
Flask application factory + page routes.

Pages:
    /           → Home
    /about      → About
    /patterns   → Live Pattern Demos
    /docs       → Documentation
    /contact    → Contact

API (JSON):
    /api/create-user          POST  Factory Method
    /api/build-order          POST  Decorator
    /api/checkout             POST  Strategy
    /api/update-order-status  POST  Observer
    /api/meta                 GET   Metadata

Run:
    pip install flask
    python app.py
"""

from flask import Flask, render_template
from routes.main import bp as api_bp


def create_app() -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "nexorder-sda-2025"

    app.register_blueprint(api_bp)

    @app.route("/")
    def home():
        return render_template("home.html", active="home")

    @app.route("/about")
    def about():
        return render_template("about.html", active="about")

    @app.route("/patterns")
    def patterns():
        return render_template("patterns.html", active="patterns")

    @app.route("/docs")
    def docs():
        return render_template("docs.html", active="docs")

    @app.route("/contact")
    def contact():
        return render_template("contact.html", active="contact")

    return app


if __name__ == "__main__":
    app = create_app()
    print("\n" + "─"*52)
    print("  🚀  NexOrder running at http://127.0.0.1:5000")
    print("─"*52)
    print("  Pages:  /  /about  /patterns  /docs  /contact")
    print("  API:    /api/create-user  /api/build-order")
    print("          /api/checkout  /api/update-order-status")
    print("─"*52 + "\n")
    app.run(debug=True, port=5000)
