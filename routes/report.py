from flask import Blueprint, abort, render_template, session
from models import Analysis
from routes.dashboard import login_required
from services.pdf_report import make_report

report_bp = Blueprint("report", __name__)

@report_bp.route("/report/<int:analysis_id>")
@login_required
def view(analysis_id):
    item = Analysis.query.filter_by(id=analysis_id, user_id=session["user_id"]).first_or_404()
    return render_template("report.html", analysis=item, result=item.data)

@report_bp.route("/report/<int:analysis_id>/download")
@login_required
def download(analysis_id):
    item = Analysis.query.filter_by(id=analysis_id, user_id=session["user_id"]).first_or_404()
    return make_report(item)
