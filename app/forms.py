from datetime import datetime
from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    IntegerField,
    FloatField,
    TextAreaField,
    SelectField,
    EmailField,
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

# ======================================================
# 👤 REGISTRERING
# ======================================================
class RegisterForm(FlaskForm):
    email = EmailField("E-post", validators=[DataRequired(), Email()])
    password = PasswordField("Passord", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Bekreft passord",
        validators=[DataRequired(), EqualTo("password")]
    )
    submit = SubmitField("Registrer deg")


# ======================================================
# 🔐 INNLOGGING
# ======================================================
class LoginForm(FlaskForm):
    email = EmailField("E-post", validators=[DataRequired(), Email()])
    password = PasswordField("Passord", validators=[DataRequired()])
    submit = SubmitField("Logg inn")


# ======================================================
# 🔑 GLEMT PASSORD
# ======================================================
class ForgotPasswordForm(FlaskForm):
    email = EmailField("E-post", validators=[DataRequired(), Email()])
    submit = SubmitField("Send tilbakestillingslenke")


# ======================================================
# ❤️ VITALE TEGN
# ======================================================
class VitalSignForm(FlaskForm):
    timestamp = DateTimeLocalField(
        "Dato og tid",
        format="%Y-%m-%dT%H:%M",
        default=datetime.utcnow,
        validators=[Optional()]
    )

    # Alias for eldre templates
    @property
    def date(self):
        return self.timestamp

    systolic = IntegerField("Systolisk trykk", validators=[DataRequired()])
    diastolic = IntegerField("Diastolisk trykk", validators=[DataRequired()])
    puls = IntegerField("Puls", validators=[DataRequired()])
    map_val = FloatField("MAP (valgfritt)", validators=[Optional()])

    period = SelectField(
        "Tidspunkt på dagen",
        choices=[("morgen", "Morgen"), ("kveld", "Kveld")],
        validators=[DataRequired()]
    )

    medication_phase = SelectField(
        "I forhold til medisin",
        choices=[("før", "Før medisin"), ("etter", "Etter medisin")],
        validators=[DataRequired()]
    )

    note = TextAreaField("Notat", validators=[Optional()])
    submit = SubmitField("Lagre vitale tegn")


# ======================================================
# 💊 MEDISIN
# ======================================================
class MedicationForm(FlaskForm):
    timestamp = DateTimeLocalField(
        "Tidspunkt",
        format="%Y-%m-%dT%H:%M",
        default=datetime.utcnow,
        validators=[DataRequired()]
    )

    # Alias for templates som bruker "date"
    @property
    def date(self):
        return self.timestamp

    name = StringField("Navn på medisin", validators=[DataRequired()])
    dose = StringField("Dose (f.eks. 50 mg)", validators=[Optional()])
    dosage_form = StringField("Legemiddelform", validators=[Optional()])
    amount = StringField("Mengde", validators=[Optional()])
    time_of_day = StringField("Tidspunkt på dagen", validators=[Optional()])
    submit = SubmitField("Lagre medisin")


# ======================================================
# ⚠️ SYMPTOMER
# ======================================================
class SymptomForm(FlaskForm):
    timestamp = DateTimeLocalField(
        "Tidspunkt",
        format="%Y-%m-%dT%H:%M",
        default=datetime.utcnow,
        validators=[Optional()]
    )

    # Alias for eldre HTML: form.date
    @property
    def date(self):
        return self.timestamp

    symptom_name = StringField("Symptom", validators=[DataRequired()])
    intensity = IntegerField(
        "Intensitet (0–10)",
        validators=[DataRequired(), NumberRange(min=0, max=10)]
    )
    note = TextAreaField("Notat", validators=[Optional()])
    submit = SubmitField("Lagre symptom")


# ======================================================
# 🚨 BIVIRKNINGER
# ======================================================
class SideEffectForm(FlaskForm):
    timestamp = DateTimeLocalField(
        "Tidspunkt",
        format="%Y-%m-%dT%H:%M",
        default=datetime.utcnow,
        validators=[Optional()]
    )

    @property
    def date(self):
        return self.timestamp

    effect_name = StringField("Bivirkning", validators=[DataRequired()])

    severity = IntegerField(
        "Alvorlighet (0–5)",
        validators=[DataRequired(), NumberRange(min=0, max=5)]
    )

    medication_id = SelectField("Medisin", coerce=int, validators=[DataRequired()])

    note = TextAreaField("Notat", validators=[Optional()])
    submit = SubmitField("Lagre bivirkning")