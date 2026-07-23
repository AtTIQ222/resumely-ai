from functools import wraps
from flask import Blueprint, redirect, render_template, session, url_for
from models import Analysis

dashboard_bp = Blueprint("dashboard", __name__)

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"): return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped

@dashboard_bp.route("/dashboard")
@login_required
def index():
    analyses = Analysis.query.filter_by(user_id=session["user_id"]).order_by(Analysis.created_at.desc()).all()
    avg = round(sum(a.score for a in analyses) / len(analyses)) if analyses else 0
    return render_template("dashboard.html", analyses=analyses[:5], all_analyses=analyses, average=avg)

@dashboard_bp.route("/history")
@login_required
def history():
    return render_template("history.html", analyses=Analysis.query.filter_by(user_id=session["user_id"]).order_by(Analysis.created_at.desc()).all())

@dashboard_bp.route("/profile")
@login_required
def profile(): return render_template("profile.html")

@dashboard_bp.route("/settings")
@login_required
def settings(): return render_template("settings.html")
