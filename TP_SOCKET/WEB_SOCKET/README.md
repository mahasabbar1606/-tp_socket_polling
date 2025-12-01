# Fonctionnement des WebSockets (Client ↔ Serveur)

Le WebSocket est un protocole qui permet d’établir une liaison continue, bidirectionnelle et instantanée entre un navigateur et un serveur FastAPI.
Contrairement au Polling où le client doit envoyer une requête pour obtenir une mise à jour :
➡️ avec WebSocket, c’est le serveur qui envoie directement les changements en temps réel.

Ce mécanisme permet une communication fluide et réactive entre le client et le serveur.
---

## 🔷 Diagramme d’échange WebSocket

Voici le schéma détaillant le cycle complet de communication entre le navigateur et le serveur :

<img src="websocket_diagram.drawio.png" width="750" />

---

##  Aperçu de l’interface de l’application

Ci-dessous, l’interface utilisateur montrant le compteur en temps réel ainsi que les boutons permettant de modifier sa valeur :

<img src="interface.png" width="500" />

##  0. Chargement initial de la page (HTTP)

Avant que la connexion temps réel ne s’établisse, le navigateur doit récupérer les fichiers nécessaires pour afficher l’application
### **0.1) GET /**

Le navigateur demande la page HTML principale.

### **0.2) Réponse : index.html**
Le serveur fournit le fichier HTML.

Ensuite, le navigateur télécharge les ressources liées

### **0.3) GET /static/style.css**

Chargement du fichier de styles CSS.

### **0.4) GET /static/script.js**

Chargement du fichier JavaScript contenant la logique WebSocket.

Une fois ces ressources reçues, la page peut s’afficher et le script peut être exécuté.
---

## 🟢 1. Établissement de la connexion WebSocket

Le JavaScript s’exécute et tente d’établir une connexion temps réel

### **1) Client → WebSocket("/ws")**

Le navigateur envoie une demande de connexion :

```
ws://127.0.0.1:8000/ws
```

### **2) Serveur → websocket.accept()**

Le serveur accepte la connexion et inscrit le client dans `clients[]`.

La connexion reste ouverte en permanence.

---

## 🟣 2. Interaction de l'utilisateur (boutons + et -)

Quand l’utilisateur clique :

### **3) fetch("/increment") ou fetch("/decrement")**

Le client utilise une requête HTTP POST classique.

---

##  3. Mise à jour du compteur côté serveur

Le serveur reçoit la requête :

### **4) Incrémente ou décrémente la valeur**

Exemple :

compteur += 1


Puis :

### **5) broadcast(compteur)**

Le serveur envoie la nouvelle valeur _à tous les clients WebSocket_ :


{ "compteur": X }


---

##  4. Mise à jour instantanée côté client

Chaque client reçoit le message :

### **6) socket.onmessage(event)**

Le JavaScript actualise directement le compteur à l’écran, sans nouvelle requête HTTP.

 C’est ce qui donne l’effet “temps réel”.
---

#  Résumé WebSocket

*Le navigateur charge la page en HTTP.

*Une connexion WebSocket s’ouvre et reste active.

*Chaque action (incrémentation/décrémentation) met à jour la valeur côté serveur.

*Le serveur envoie automatiquement la nouvelle valeur à tous les clients connectés.

*L’affichage côté utilisateur est mis à jour instantanément.
---


