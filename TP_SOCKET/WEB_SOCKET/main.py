import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# --------------------------------------------------------------
#   Real-Time Counter App - Developed by Maha Sabbar
#  Application FastAPI utilisant WebSocket pour un compteur
#  synchronisé en temps réel entre tous les utilisateurs.
# --------------------------------------------------------------

app = FastAPI(title="Real-Time Counter - Maha Sabbar")

# Dossier contenant les fichiers HTML / CSS / JS
app.mount("/static", StaticFiles(directory="static"), name="static")

# Valeur du compteur (stockée en mémoire)
compteur = 0

# Liste des clients WebSocket connectés
clients = []


# --------------------------------------------------------------
#  Fonction pour envoyer la nouvelle valeur à tous les clients
# --------------------------------------------------------------
async def broadcast(value: int):
    """Diffuse la nouvelle valeur du compteur à tous les clients WebSocket."""
    for ws in clients:
        try:
            await ws.send_json({"compteur": value})
        except:
            pass  # Nettoyage automatique si erreur


# --------------------------------------------------------------
#  Route principale : page HTML
# --------------------------------------------------------------
@app.get("/")
def home():
    """Renvoie l'interface principale."""
    return FileResponse("static/index.html")


# --------------------------------------------------------------
#  Récupérer la valeur actuelle du compteur
# --------------------------------------------------------------
@app.get("/compteur")
def get_compteur():
    return {"compteur": compteur}


# --------------------------------------------------------------
#  Incrémenter le compteur
# --------------------------------------------------------------
@app.post("/increment")
async def increment_compteur():
    global compteur
    compteur += 1
    await broadcast(compteur)
    return {"compteur": compteur}


# --------------------------------------------------------------
#  Décrémenter le compteur
# --------------------------------------------------------------
@app.post("/decrement")
async def decrement_compteur():
    global compteur
    compteur -= 1
    await broadcast(compteur)
    return {"compteur": compteur}


# --------------------------------------------------------------
#  WebSocket : connexion temps réel
# --------------------------------------------------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """Gère les connexions WebSocket des clients."""
    await websocket.accept()
    clients.append(websocket)

    print("💬 Nouveau client connecté. Total :", len(clients))

    try:
        while True:
            await asyncio.sleep(1)  # Garder la connexion ouverte
    except WebSocketDisconnect:
        clients.remove(websocket)
        print("❌ Client déconnecté. Restants :", len(clients))
