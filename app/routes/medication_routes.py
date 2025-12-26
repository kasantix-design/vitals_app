from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from .. import db
from ..models import Medication
from ..forms import MedicationForm

medications_bp = Blueprint(
    'medications',
    __name__,
    url_prefix='/medications'
)

# ➕ Legg til medisin
@medications_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_medication():
    form = MedicationForm()

    if form.validate_on_submit():
        medication = Medication(
            name=form.name.data,
            dose=form.dose.data,
            dosage_form=form.dosage_form.data,
            amount=form.amount.data,
            time_of_day=form.time_of_day.data,
            bruker_id=current_user.id
        )

        db.session.add(medication)
        db.session.commit()

        flash("✅ Medisin lagret!", "success")
        return redirect(url_for('medications.list_medications'))

    return render_template('medications/add_medication.html', form=form)

# 📋 Liste over medisiner
@medications_bp.route('/list')
@login_required
def list_medications():
    medications = Medication.query.filter_by(bruker_id=current_user.id).all()
    return render_template('medications/list_medications.html', medications=medications)

# 🗑️ Slett medisin
@medications_bp.route('/delete/<int:med_id>', methods=['POST'])
@login_required
def delete_medication(med_id):
    medication = Medication.query.get_or_404(med_id)

    if medication.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å slette denne medisinen.", "danger")
        return redirect(url_for('medications.list_medications'))

    db.session.delete(medication)
    db.session.commit()
    flash("🗑️ Medisin slettet.", "success")
    return redirect(url_for('medications.list_medications'))

# ✏️ Rediger medisin
@medications_bp.route('/edit/<int:med_id>', methods=['GET', 'POST'])
@login_required
def edit_medication(med_id):
    medication = Medication.query.get_or_404(med_id)

    if medication.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å redigere denne medisinen.", "danger")
        return redirect(url_for('medications.list_medications'))

    form = MedicationForm(obj=medication)

    if form.validate_on_submit():
        medication.name = form.name.data
        medication.dose = form.dose.data
        medication.dosage_form = form.dosage_form.data
        medication.amount = form.amount.data
        medication.time_of_day = form.time_of_day.data

        db.session.commit()
        flash("💾 Endringer lagret!", "success")
        return redirect(url_for('medications.list_medications'))

    return render_template('medications/edit_medication.html', form=form, medication=medication)
