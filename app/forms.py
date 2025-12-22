from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    IntegerField,
    FloatField,
    TextAreaField,
    SelectField,
    EmailField
)
from wtforms.fields import DateTimeLocalField
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    NumberRange,
    Optional,
    Length
)

# ------------------------
# 👤 Registreringsskjema
# ------------------------
class RegisterForm(FlaskForm):
    email = EmailField("E-post", validators=[DataRequired(), Email()])
    password = PasswordField("Passord", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField("Bekreft passord", validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField("Registrer deg")

# ------------------------
# 🔐 Innlogging
# ------------------------
class LoginForm(FlaskForm):
    email = EmailField("E-post", validators=[DataRequired(), Email()])
    password = PasswordField("Passord", validators=[DataRequired()])
    submit = SubmitField("Logg inn")

# ------------------------
# 🔑 Glemt passord (placeholder)
# ------------------------
class ForgotPasswordForm(FlaskForm):
    email = EmailField("E-post", validators=[DataRequired(), Email()])
    submit = SubmitField("Send tilbakestillingslenke")

# ------------------------
# ❤️ Vitale tegn
# ------------------------
class VitalForm(FlaskForm):
    timestamp = DateTimeLocalField("Dato og tid", validators=[Optional()], format="%Y-%m-%dT%H:%M")
    systolic = IntegerField("Systolisk trykk", validators=[DataRequired()])
    diastolic = IntegerField("Diastolisk trykk", validators=[DataRequired()])
    puls = IntegerField("Puls", validators=[DataRequired()])
    map_val = FloatField("MAP (valgfritt)", validators=[Optional()])
    period = SelectField("Tidspunkt på dagen", choices=[('morgen', 'Morgen'), ('kveld', 'Kveld')], validators=[DataRequired()])
    medication_phase = SelectField("I forhold til medisin", choices=[('før', 'Før medisin'), ('etter', 'Etter medisin')], validators=[DataRequired()])
    note = TextAreaField("Notat", validators=[Optional()])
    submit = SubmitField("Lagre vitale tegn")

# ------------------------
# 💊 Medisinregistrering
# ------------------------
class MedicationForm(FlaskForm):
    name = StringField("Navn på medisin", validators=[DataRequired()])
    dose = StringField("Dose (f.eks. 50 mg)", validators=[Optional()])
    form = StringField("Form (tablett, spray, etc.)", validators=[Optional()])
    amount = StringField("Mengde (f.eks. 2 stk)", validators=[Optional()])
    time_of_day = StringField("Tidspunkt (morgen, kveld, etc.)", validators=[Optional()])
    submit = SubmitField("Lagre medisin")

# ------------------------
# ⚠️ Symptomer
# ------------------------
class SymptomForm(FlaskForm):
    symptom_name = StringField("Symptom", validators=[DataRequired()])
    intensity = IntegerField("Intensitet (0–10)", validators=[DataRequired(), NumberRange(min=0, max=10)])
    note = TextAreaField("Notat", validators=[Optional()])
    submit = SubmitField("Lagre symptom")

# ------------------------
# 🚨 Bivirkninger
# ------------------------
class SideEffectForm(FlaskForm):
    effect_name = StringField("Bivirkning", validators=[DataRequired()])
    severity = IntegerField("Alvorlighet (0–5)", validators=[DataRequired(), NumberRange(min=0, max=5)])
    note = TextAreaField("Notat", validators=[Optional()])
    submit = SubmitField("Lagre bivirkning")
