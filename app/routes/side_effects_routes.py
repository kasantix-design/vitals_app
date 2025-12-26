from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..forms import SideEffectForm
from ..models import SideEffect, Medication
from .. import db

side_effects_bp = Blueprint('side_effects', __name__, url_prefix='/side-effects')


def load_medication_choices(form):
    medications = Medication.query.filter_by(bruker_id=current_user.id).all()
    form.medication_id.choices = [(m.id, m.name) for m in medications]


# ➕ Legg til bivirkning
@side_effects_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_side_effect():
    form = SideEffectForm()
    load_medication_choices(form)

    if form.validate_on_submit():
        side_effect = SideEffect(
            date=form.timestamp.data,
            effect_name=form.effect_name.data,
            severity=form.severity.data,
            note=form.note.data,
            bruker_id=current_user.id,
            medication_id=form.medication_id.data
        )
        db.session.add(side_effect)
        db.session.commit()
        flash("✅ Bivirkning lagret!", "success")
        return redirect(url_for('side_effects.list_side_effects'))

    return render_template('side_effects/add_side_effect.html', form=form)


# 📋 Vis liste over bivirkninger
@side_effects_bp.route('/list')
@login_required
def list_side_effects():
    side_effects = (
        SideEffect.query
        .filter_by(bruker_id=current_user.id)
        .order_by(SideEffect.date.desc())
        .all()
    )
    return render_template('side_effects/list_side_effects.html', effects=side_effects)


# ✏️ Rediger bivirkning
@side_effects_bp.route('/edit/<int:effect_id>', methods=['GET', 'POST'])
@login_required
def edit_side_effect(effect_id):
    effect = SideEffect.query.get_or_404(effect_id)

    if effect.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å redigere denne bivirkningen.", "danger")
        return redirect(url_for('side_effects.list_side_effects'))

    form = SideEffectForm(obj=effect)
    load_medication_choices(form)

    if form.validate_on_submit():
        effect.date = form.timestamp.data
        effect.effect_name = form.effect_name.data
        effect.severity = form.severity.data
        effect.note = form.note.data
        effect.medication_id = form.medication_id.data

        db.session.commit()
        flash("✅ Bivirkning oppdatert.", "success")
        return redirect(url_for('side_effects.list_side_effects'))

    return render_template('side_effects/edit_side_effect.html', form=form)


# 🗑️ Slett bivirkning
@side_effects_bp.route('/delete/<int:effect_id>', methods=['POST'])
@login_required
def delete_side_effect(effect_id):
    effect = SideEffect.query.get_or_404(effect_id)

    if effect.bruker_id != current_user.id:
        flash("⛔ Du har ikke tilgang til å slette denne bivirkningen.", "danger")
        return redirect(url_for('side_effects.list_side_effects'))

    db.session.delete(effect)
    db.session.commit()
    flash("🗑️ Bivirkning slettet.", "success")
    return redirect(url_for('side_effects.list_side_effects'))

