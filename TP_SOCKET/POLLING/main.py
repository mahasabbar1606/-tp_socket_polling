"""
Polling Counter App - Developed by maha sabbar
Application FastAPI utilisant la technique du polling pour un compteur.
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(title="Polling Counter App - maha sabbar")

# --- Static folder ---
# Permet d'accéder aux fichiers: HTML / CSS / JS
app.mount("/static", StaticFiles(directory="static"), name="static")

# --- Variable du compteur ---
compteur = 0   # Stocké en mémoire (réinitialisé à chaque redémarrage)


# Page d'accueil
@app.get("/")
def home():
    """Renvoie la page HTML principale."""
    return FileResponse("static/index.html")


# Récupérer la valeur du compteur
@app.get("/compteur")
def get_compteur():
    """Retourne la valeur actuelle du compteur."""
    return {"compteur": compteur}


# Incrémentation
@app.post("/increment")
def increment():
    """Incrémente le compteur de +1."""
    global compteur
    compteur += 1
    return {"compteur": compteur}


# Décrémentation
@app.post("/decrement")
def decrement():
    """Décrémente le compteur de -1."""
    global compteur
    compteur -= 1
    return {"compteur": compteur}
