from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..forms import SymptomForm
from ..models import SymptomEntry
from .. import db

symptoms_bp = Blueprint('symptoms', __name__, url_prefix='/symptoms')

@symptoms_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_symptom():
    form = SymptomForm()
    if form.validate_on_submit():
        symptom = SymptomEntry(
            date=form.date.data or None,
            symptom_name=form.symptom_name.data,
            intensity=form.intensity.data,
            note=form.note.data,
            user_id=current_user.id
        )
        db.session.add(symptom)
        db.session.commit()
        flash("✅ Symptom lagret!", "success")
        return redirect(url_for('symptoms.list_symptoms'))
    return render_template('symptoms/add_symptom.html', form=form)

@symptoms_bp.route('/list')
@login_required
def list_symptoms():
    symptoms = SymptomEntry.query.filter_by(user_id=current_user.id).order_by(SymptomEntry.date.desc()).all()
    return render_template('symptoms/list_symptoms.html', symptoms=symptoms)
