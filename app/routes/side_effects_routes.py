from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from ..forms import SideEffectForm
from ..models import SideEffect
from .. import db

side_effects_bp = Blueprint('side_effects', __name__, url_prefix='/side-effects')

@side_effects_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_side_effect():
    form = SideEffectForm()
    if form.validate_on_submit():
        side_effect = SideEffect(
            date=form.date.data or None,
            effect_name=form.effect_name.data,
            severity=form.severity.data,
            note=form.note.data,
            user_id=current_user.id
        )
        db.session.add(side_effect)
        db.session.commit()
        flash("✅ Bivirkning lagret!", "success")
        return redirect(url_for('side_effects.list_side_effects'))
    return render_template('side_effects/add_side_effect.html', form=form)

@side_effects_bp.route('/list')
@login_required
def list_side_effects():
    side_effects = SideEffect.query.filter_by(user_id=current_user.id).order_by(SideEffect.date.desc()).all()
    return render_template('side_effects/list_side_effects.html', side_effects=side_effects)
