from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

from . import db

# ------------------------
# 👤 Bruker
# ------------------------
class User(db.Model, UserMixin):
    __tablename__ = "brukere"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    # Relasjoner
    vitale_tegn = db.relationship("VitalSign", backref="bruker", lazy=True)
    symptomer = db.relationship("SymptomEntry", backref="bruker", lazy=True)
    medisiner = db.relationship("Medication", backref="bruker", lazy=True)
    bivirkninger = db.relationship("SideEffect", backref="bruker", lazy=True)


# ------------------------
# ❤️ Vitale tegn (blodtrykk, puls, MAP)
# ------------------------
class VitalSign(db.Model):
    __tablename__ = "vitale_tegn"

    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    systolic = db.Column(db.Integer, nullable=False)
    diastolic = db.Column(db.Integer, nullable=False)
    puls = db.Column(db.Integer, nullable=False)
    map_val = db.Column(db.Float)
    period = db.Column(db.String(10))  # morgen / kveld
    medication_phase = db.Column(db.String(10))  # før / etter
    note = db.Column(db.Text)

    bruker_id = db.Column(db.Integer, db.ForeignKey("brukere.id"), nullable=False)


# ------------------------
# 💊 Medisiner
# ------------------------
class Medication(db.Model):
    __tablename__ = "medisiner"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    dose = db.Column(db.String(50))
    dosage_form = db.Column(db.String(100))  # tablett, spray osv.
    amount = db.Column(db.String(50))        # f.eks. 2 stk
    time_of_day = db.Column(db.String(20))   # morgen, kveld, osv.
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)        # Valgfritt

    bruker_id = db.Column(db.Integer, db.ForeignKey("brukere.id"), nullable=False)

    # Relasjoner
    symptomer = db.relationship("SymptomEntry", backref="medisin", lazy=True)
    bivirkninger = db.relationship(
        "SideEffect",
        backref="medisin",
        lazy=True,
        foreign_keys='SideEffect.medication_id'  # 🔧 Spesifiser hvilken FK som brukes
    )


# ------------------------
# ⚠️ Symptomer
# ------------------------
class SymptomEntry(db.Model):
    __tablename__ = "symptomer"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    symptom_name = db.Column(db.String(100), nullable=False)
    intensity = db.Column(db.Integer)  # 0–10
    note = db.Column(db.Text)

    medisin_id = db.Column(db.Integer, db.ForeignKey("medisiner.id"))
    bruker_id = db.Column(db.Integer, db.ForeignKey("brukere.id"), nullable=False)


# ------------------------
# 🚨 Bivirkninger
# ------------------------
class SideEffect(db.Model):
    __tablename__ = "bivirkninger"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    effect_name = db.Column(db.String(100), nullable=False)
    severity = db.Column(db.Integer)  # 0–5
    note = db.Column(db.Text)

    medication_id = db.Column(db.Integer, db.ForeignKey("medisiner.id"), nullable=True)

    bruker_id = db.Column(db.Integer, db.ForeignKey("brukere.id"), nullable=False)
