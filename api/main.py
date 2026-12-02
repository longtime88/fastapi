from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models  # noqa: F401 - registers all SQLAlchemy models
from .routers import auth
from .database import Base, engine


app = FastAPI()


# Erstelle alle Tabellen in der SQLite-Datenbank beim Start
Base.metadata.create_all(bind=engine)

# CORS-Konfiguration: Erlaubt Anfragen von allen Origins
# Wichtig fuer Frontend-Anwendungen, die auf einem anderen Port laufen
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=["*"],
)

# Health-Check-Endpunkt zum Ueberpruefen, ob der Server laeuft



@app.get("/")
def health_check():
    return {"message": "Health check complete"}


# Registriere alle Router (API-Endpunkte)
app.include_router(auth.router)

# TODO: Fuer den KI-Support einen eigenen Router (z. B. api/routers/support.py)
# registrieren. Dieser sollte die Chat-Anfrage validieren und einen Service
# aufrufen; Zugangsdaten des KI-Anbieters gehoeren nur ins Backend (.env), nie
# ins Next.js-Frontend. Bei Unsicherheit sollte der Endpunkt auf den bestehenden
# menschlichen Support verweisen.




