from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from models import User, db
from werkzeug.security import generate_password_hash

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(email=request.form.get("email", "").lower().strip()).first()
        if user and user.check_password(request.form.get("password", "")):
            session["user_id"] = user.id
            return redirect(url_for("dashboard.index"))
        flash("Email or password not recognized.", "error")
    return render_template("login.html")

@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").lower().strip()
        password = request.form.get("password", "")
        if not name or len(name) < 2 or "@" not in email:
            flash("Enter a valid name and email address.", "error")
        elif len(password) < 6:
            flash("Choose a password with at least 6 characters.", "error")
        elif User.query.filter_by(email=email).first():
            flash("An account already exists for that email.", "error")
        else:
            user = User(name=name, email=email, password=generate_password_hash(password))
            db.session.add(user); db.session.commit(); session["user_id"] = user.id
            return redirect(url_for("dashboard.index"))
    return render_template("signup.html")

@auth_bp.route("/logout")
def logout():
    session.clear(); return redirect(url_for("auth.login"))

@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST": flash("If that email exists, reset instructions are on their way.", "success")
    return render_template("forgot_password.html")
