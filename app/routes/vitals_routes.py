from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..forms import VitalForm
from ..models import VitalSign
from .. import db

# 📘 Blueprint for vitale tegn
vitals_bp = Blueprint('vitals', __name__, url_prefix='/vitals')

# ---------------------------
# ➕ Legg til vitale tegn
# ---------------------------
@vitals_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_vitals():
    form = VitalForm()
    if form.validate_on_submit():
        vitals = VitalSign(
            timestamp=form.timestamp.data,
            systolic=form.systolic.data,
            diastolic=form.diastolic.data,
            puls=form.puls.data,
            map_val=form.map_val.data,
            period=form.period.data,
            medication_phase=form.medication_phase.data,
            note=form.note.data,
            user_id=current_user.id
        )
        db.session.add(vitals)
        db.session.commit()
        flash("✅ Vitale tegn lagret!", "success")
        return redirect(url_for('vitals.list_vitals'))
    return render_template('main/registrer_vital.html', form=form)

# ---------------------------
# 📋 Liste med vitale tegn
# ---------------------------
@vitals_bp.route('/list')
@login_required
def list_vitals():
    vitals = VitalSign.query.filter_by(user_id=current_user.id).order_by(VitalSign.timestamp.desc()).all()
    return render_template('main/registrer_vital.html', vitals=vitals)
