from flask import Flask, redirect, render_template, session, url_for
from config import Config
from models import db, User
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.upload import upload_bp
from routes.report import report_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(report_bp)

    with app.app_context():
        db.create_all()
        if not User.query.filter_by(email="demo@resumely.ai").first():
            demo = User(name="Demo User", email="demo@resumely.ai")
            demo.set_password("demo123")
            db.session.add(demo)
            db.session.commit()

    @app.context_processor
    def inject_user():
        from flask import session
        return {"current_user": db.session.get(User, session.get("user_id")) if session.get("user_id") else None}

    @app.route("/")
    def home():
        if session.get("user_id"):
            return redirect(url_for("dashboard.index"))
        return render_template("index.html")
    return app

app = create_app()
