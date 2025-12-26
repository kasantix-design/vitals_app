# 📄 app/routes/overview_routes.py

from flask import Blueprint, render_template
from flask_login import login_required, current_user
from ..models import VitalSign, Medication, SymptomEntry, SideEffect

overview_bp = Blueprint("overview", __name__)


@overview_bp.route("/")
@login_required
def index():
    vitals = VitalSign.query.filter_by(bruker_id=current_user.id).all()
    medications = Medication.query.filter_by(bruker_id=current_user.id).all()
    symptoms = SymptomEntry.query.filter_by(bruker_id=current_user.id).all()
    side_effects = SideEffect.query.filter_by(bruker_id=current_user.id).all()

    return render_template(
        "main/index.html",
        vitals=vitals,
        medications=medications,
        symptoms=symptoms,
        side_effects=side_effects,
    )
@overview_bp.route('/oversikt')
@login_required
def dashboard():
    return render_template('main/oversikt.html')
@overview_bp.route("/grafer")
@login_required
def grafer():
    vitals = VitalSign.query.filter_by(bruker_id=current_user.id).order_by(VitalSign.timestamp).all()

    systolic = [v.systolic for v in vitals]
    diastolic = [v.diastolic for v in vitals]
    timestamps = [v.timestamp.strftime("%Y-%m-%d %H:%M") for v in vitals]

    return render_template("main/grafer.html", systolic=systolic, diastolic=diastolic, timestamps=timestamps)