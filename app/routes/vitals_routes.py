from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from ..forms import VitalSignForm
from ..models import VitalSign
from .. import db

vitals_bp = Blueprint(
    'vitals',
    __name__,
    url_prefix='/vitals'
)

# ➕ Legg til vitale tegn
@vitals_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_vitals():
    form = VitalSignForm()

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
            bruker_id=current_user.id
        )

        db.session.add(vitals)
        db.session.commit()

        flash("✅ Vitale tegn lagret!", "success")
        return redirect(url_for('vitals.list_vitals'))

    return render_template('vitals/add_vitals.html', form=form)


# 📋 Liste med vitale tegn
@vitals_bp.route('/list', methods=['GET'])
@login_required
def list_vitals():
    vitals = VitalSign.query.filter_by(
        bruker_id=current_user.id
    ).all()

    return render_template('vitals/list_vitals.html', vitals=vitals)


# ✏️ Rediger vitale tegn
@vitals_bp.route('/edit/<int:vital_id>', methods=['GET', 'POST'])
@login_required
def edit_vitals(vital_id):
    vitals = VitalSign.query.get_or_404(vital_id)

    if vitals.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å redigere dette elementet.", "danger")
        return redirect(url_for('vitals.list_vitals'))

    form = VitalSignForm(obj=vitals)

    if form.validate_on_submit():
        vitals.timestamp = form.timestamp.data
        vitals.systolic = form.systolic.data
        vitals.diastolic = form.diastolic.data
        vitals.puls = form.puls.data
        vitals.map_val = form.map_val.data
        vitals.period = form.period.data
        vitals.medication_phase = form.medication_phase.data
        vitals.note = form.note.data

        db.session.commit()
        flash("✏️ Vitale tegn oppdatert!", "success")
        return redirect(url_for('vitals.list_vitals'))

    return render_template('vitals/add_vitals.html', form=form)


# 🗑️ Slett vitale tegn
@vitals_bp.route('/delete/<int:vital_id>', methods=['POST'])
@login_required
def delete_vitals(vital_id):
    vitals = VitalSign.query.get_or_404(vital_id)

    if vitals.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å slette dette elementet.", "danger")
        return redirect(url_for('vitals.list_vitals'))

    db.session.delete(vitals)
    db.session.commit()
    flash("🗑️ Vitale tegn slettet.", "success")
    return redirect(url_for('vitals.list_vitals'))

