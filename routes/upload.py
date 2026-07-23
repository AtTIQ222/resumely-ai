import os
from uuid import uuid4
from flask import Blueprint, current_app, jsonify, redirect, render_template, request, session, url_for, flash
from werkzeug.utils import secure_filename
from models import Analysis, db
from services.parser import extract_text
from services.ats import analyze
from routes.dashboard import login_required

upload_bp = Blueprint("upload", __name__)

@upload_bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload():
    if request.method == "POST":
        file = request.files.get("resume")
        if not file or not file.filename: flash("Choose a PDF or DOCX resume first.", "error"); return redirect(url_for("upload.upload"))
        original_name = secure_filename(file.filename)
        filename = f"{uuid4().hex[:10]}-{original_name}"
        if not filename.lower().endswith((".pdf", ".docx", ".txt")): flash("Supported formats: PDF, DOCX, TXT.", "error"); return redirect(url_for("upload.upload"))
        os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
        file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))
        result = analyze(extract_text(os.path.join(current_app.config["UPLOAD_FOLDER"], filename)), request.form.get("role", "General application"))
        item = Analysis(user_id=session["user_id"], filename=filename, role=request.form.get("role", "General application"), score=result["score"], data=result)
        db.session.add(item); db.session.commit()
        return redirect(url_for("report.view", analysis_id=item.id))
    return render_template("upload.html")

@upload_bp.route("/api/analyze", methods=["POST"])
@login_required
def api_analyze():
    file = request.files.get("resume")
    if not file or not file.filename: return jsonify({"error": "resume is required"}), 400
    text = file.read().decode("utf-8", errors="ignore") if file.filename.lower().endswith(".txt") else ""
    return jsonify(analyze(text, request.form.get("role", "General application")))
