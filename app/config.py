import os

class Config:
    # Hovedinnstillinger
    SECRET_KEY = os.environ.get("SECRET_KEY", "midlertidig_dev_nøkkel")

    # Database – Render setter DATABASE_URL automatisk
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///local.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

       # SendGrid SMTP settings
    MAIL_SERVER = 'smtp.sendgrid.net'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'apikey'  # NB: skal bokstavelig være 'apikey'
    MAIL_PASSWORD = os.environ.get('SENDGRID_API_KEY')  # → ny variabel i Render
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER', 'din@epost.no')  # → ny

    
