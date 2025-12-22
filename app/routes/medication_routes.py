from flask import Flask, Blueprint, render_template, redirect, url_for, flash, request
from flask_login import LoginManager, login_required, login_user, logout_user, current_user
from ..forms import MedicationForm
from ..models import Medication
from .. import db

medications_bp = Blueprint('medications', __name__, url_prefix='/medications')

@medications_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_medication():
    form = MedicationForm()
    if form.validate_on_submit():
        medication = Medication(
            name=form.name.data,
            dose=form.dose.data,
            form=form.form.data,
            amount=form.amount.data,
            time_of_day=form.time_of_day.data,
            user_id=current_user.id
        )
        db.session.add(medication)
        db.session.commit()
        flash("✅ Medisin lagret!", "success")
        return redirect(url_for('medications.list_medications'))
    return render_template('medications/add_medication.html', form=form)

@medications_bp.route('/list')
@login_required
def list_medications():
    medications = Medication.query.filter_by(user_id=current_user.id).all()
    return render_template('medications/list_medications.html', medications=medications)

