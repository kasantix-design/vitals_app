from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash

from .. import db, login_manager
from ..models import User
from ..forms import LoginForm, RegisterForm

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# ---------------------------
# 🔐 Hjelpefunksjon for Flask-Login
# ---------------------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------------------
# 🚪 Innlogging
# ---------------------------
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            flash("✅ Du er logget inn!", "success")
            return redirect(url_for('overview.index'))  # 👈 Pass på at 'overview' er blueprint-navnet
        else:
            flash("❌ Feil e-post eller passord", "danger")
    return render_template('auth/login.html', form=form)


# ---------------------------
# 📝 Registrering
# ---------------------------
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash("⚠️ Denne e-posten er allerede registrert.", "warning")
            return redirect(url_for('auth.register'))

        hashed_pw = generate_password_hash(form.password.data, method='pbkdf2:sha256')
        new_user = User(email=form.email.data, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        flash("✅ Bruker opprettet. Du kan nå logge inn!", "success")
        return redirect(url_for('auth.login'))
    return render_template('auth/register.html', form=form)


# ---------------------------
# 🔓 Logg ut
# ---------------------------
@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash("🔒 Du er logget ut.", "info")
    return redirect(url_for('auth.login'))


# ---------------------------
# 🔑 Glemt passord (placeholder)
# ---------------------------
@auth_bp.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        flash("📧 Hvis denne e-posten finnes, sendes en tilbakestillingslenke.", "info")
        return redirect(url_for('auth.login'))
    return render_template('auth/forgot_password.html')
