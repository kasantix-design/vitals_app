from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..forms import SymptomForm
from ..models import SymptomEntry
from .. import db

symptoms_bp = Blueprint('symptoms', __name__, url_prefix='/symptoms')

# ➕ Legg til symptom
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
            bruker_id=current_user.id
        )
        db.session.add(symptom)
        db.session.commit()
        flash("✅ Symptom lagret!", "success")
        return redirect(url_for('symptoms.list_symptoms'))
    return render_template('symptoms/add_symptom.html', form=form)

# 📋 Liste over symptomer
@symptoms_bp.route('/list')
@login_required
def list_symptoms():
    symptoms = SymptomEntry.query.filter_by(
        bruker_id=current_user.id
    ).order_by(SymptomEntry.date.desc()).all()

    return render_template(
        'symptoms/list_symptoms.html',
        symptoms=symptoms
    )

# ✏️ Rediger symptom
@symptoms_bp.route('/edit/<int:symptom_id>', methods=['GET', 'POST'])
@login_required
def edit_symptom(symptom_id):
    symptom = SymptomEntry.query.get_or_404(symptom_id)

    if symptom.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å redigere dette symptomet.", "danger")
        return redirect(url_for('symptoms.list_symptoms'))

    form = SymptomForm(obj=symptom)

    if form.validate_on_submit():
        symptom.date = form.date.data
        symptom.symptom_name = form.symptom_name.data
        symptom.intensity = form.intensity.data
        symptom.note = form.note.data

        db.session.commit()
        flash("✏️ Symptom oppdatert!", "success")
        return redirect(url_for('symptoms.list_symptoms'))

    return render_template('symptoms/edit_symptom.html', form=form)

# 🗑️ Slett symptom
@symptoms_bp.route('/delete/<int:symptom_id>', methods=['POST'])
@login_required
def delete_symptom(symptom_id):
    symptom = SymptomEntry.query.get_or_404(symptom_id)

    if symptom.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å slette dette symptomet.", "danger")
        return redirect(url_for('symptoms.list_symptoms'))

    db.session.delete(symptom)
    db.session.commit()
    flash("🗑️ Symptom slettet.", "success")
    return redirect(url_for('symptoms.list_symptoms'))

