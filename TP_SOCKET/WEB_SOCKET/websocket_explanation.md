

#  Fonctionnement des WebSockets (Client ↔ Serveur)



Le protocole **WebSocket** permet de maintenir une connexion **continue**, **bidirectionnelle** et **réactive** entre un client (navigateur) et un serveur FastAPI.
Contrairement au Polling, où le navigateur doit envoyer des requêtes répétées :
 **Avec WebSocket, le serveur envoie les mises à jour automatiquement, dès qu’une modification se produit.**

Ce mécanisme assure une communication fluide et véritablement en temps réel.

---

##  0. Préparation : Chargement initial de la page (HTTP)

Avant qu’une connexion WebSocket puisse s’établir, le navigateur doit charger l’interface de l’application.

### **0.1 – GET /**

Le navigateur demande la page principale.

### **0.2 – Réponse : index.html**

FastAPI renvoie le fichier contenant la structure HTML.

Ensuite, les fichiers liés sont chargés :

### **0.3 – GET /static/style.css**

Récupération des styles.

### **0.4 – GET /static/script.js**

Chargement du JavaScript.

À ce stade, la page peut s’afficher et le navigateur est prêt à activer la connexion WebSocket.

---

##  1. Ouverture de la connexion WebSocket

Dès que le script JavaScript s’exécute :

### **1 – Le client ouvre : ws://127.0.0.1:8000/ws**

Le navigateur initie la connexion en temps réel.

### **2 – Le serveur accepte la connexion : websocket.accept()**

Le client est ajouté à la liste `clients[]`.

**La connexion reste active en continu**, jusqu’à la déconnexion du navigateur.

---

##  2. Actions utilisateur (boutons + / –)

Lorsqu’un utilisateur clique sur un bouton :

### **3 – Le navigateur envoie une requête HTTP POST**

* `/increment`
* `/decrement`

Cette requête informe le serveur de l’action réalisée.

---

##  3. Mise à jour du compteur côté serveur

Lorsque FastAPI reçoit la requête :

### **4 – Le compteur est modifié**

Exemple :


compteur += 1


Ensuite :

### **5 – Envoi de la nouvelle valeur : broadcast(compteur)**

Le serveur transmet instantanément la valeur mise à jour à **tous les clients WebSocket connectés** sous la forme :


{ "compteur": X }


---

##  4. Mise à jour immédiate côté client

À la réception du message WebSocket :

### **6 – socket.onmessage(event)**

Le navigateur met à jour le compteur instantanément, sans aucune requête supplémentaire.

**Le rafraîchissement est donc immédiat et automatique.**

---

#  Résumé du fonctionnement WebSocket

* La page se charge via HTTP (HTML, CSS, JS).
* Une connexion WebSocket permanente est ouverte.
* À chaque action, le serveur met à jour le compteur.
* La nouvelle valeur est envoyée instantanément à tous les clients.
* L’interface utilisateur se met à jour **en temps réel**.


---

