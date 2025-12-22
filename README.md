# 📱 Medisin- og symptom-app

En personlig helsedagbok bygget for trygghet, forutsigbarhet og enkel bruk – med støtte for nevrodivergente brukerbehov.

---

## 📁 Mappestruktur

/my_health_app/
│
├── app/ # Selve applikasjonen
│ ├── init.py # Starter Flask-appen, kobler til DB og konfig
│ ├── models.py # Alle databasemodeller
│ ├── routes/ # Alle "sider" og ruter
│ │ ├── auth_routes.py # Login, registrering, nytt passord
│ │ ├── vitals_routes.py # Blodtrykk, puls, medisin før/etter
│ │ ├── symptoms_routes.py# Symptomer, vurdering av dagen
│ │ ├── meds_routes.py # Medisiner og bivirkninger
│ │ └── overview_routes.py# Grafer, søyler, oversikt
│ ├── forms/ # WTForms for validering
│ │ ├── login_form.py
│ │ ├── register_form.py
│ │ ├── vitals_form.py
│ │ └── ...
│ ├── templates/ # HTML-sider
│ │ ├── base.html # Felles layout
│ │ ├── login.html
│ │ ├── home.html
│ │ ├── vitals.html
│ │ ├── symptoms.html
│ │ ├── meds.html
│ │ └── overview.html
│ └── static/ # CSS, bilder og ikoner
│ ├── css/
│ │ └── style.css # Brukerdefinert stil (Open Dyslexic, myk UI)
│ └── icons/ # Alle ikoner du har valgt
│
├── config.py # Konfigurasjon (inkl. Render DATABASE_URL)
├── run.py # Kjører Flask-appen
├── requirements.txt # Pakkeliste for Python og Flask
└── README.md # Du er her 📖

---

## 🔑 Funksjoner

- Login, registrering, nytt passord via e-post
- Valg mellom “før” og “etter” medisin
- Blodtrykk (systole/diastole), puls, MAP
- Symptomer og dagsform, gradert 1–10
- Medisiner og bivirkninger
- Oversikt med:
  - Linjegraf for vitale tegn
  - Søyler for symptomer og bivirkninger
- Full støtte for:
  - Mørk/myk modus
  - Avrundede bokser og knapper
  - Open Dyslexic som font
  - Tilbakemelding etter handling (“Dose lagret ✓”)

---

## 🛠️ Teknologi

- **Backend:** Flask + SQLAlchemy
- **Database:** PostgreSQL (Render)
- **Frontend:** HTML + CSS + WTForms
- **Deploy:** Render.com

---

## 🚧 Fremtidig arbeid

- Push-notifikasjoner
- Dataeksport som PDF
- Kalenderintegrasjon
- Tilgang til deling med lege/forelder

---

## 📬 Kontakt / bidrag

Dette er et personlig prosjekt – ikke åpen for bidrag foreløpig.  
Ta kontakt om du har spørsmål!
