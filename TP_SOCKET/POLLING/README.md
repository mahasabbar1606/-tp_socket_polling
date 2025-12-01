# Fonctionnement du Polling (Client ↔ Serveur)
Le Polling est un mécanisme où le client interroge périodiquement le serveur afin de vérifier si une information a été modifiée ou mise à jour.
Dans notre application, cette technique permet au navigateur de consulter automatiquement la valeur du compteur toutes les 5 secondes.

Le texte suivant décrit de manière détaillée comment se déroule l’échange entre le client (navigateur) et le serveur FastAPI.
---



##  Diagramme illustratif du Polling

Le schéma ci-dessous représente le cycle complet de communication entre le client et le serveur :

![Diagramme Polling](images/polling_diagram.drawio.png)

---



##  Aperçu de l’interface de l’application

Voici l’interface utilisateur affichée dans le navigateur, montrant le compteur ainsi que les boutons d’interaction :
![Interface de l'application](images/Interface.png)

---

## 1. Chargement initial de la page (HTTP)

Lorsqu’un utilisateur accède à l’application, le navigateur initie une série de requêtes pour charger tous les éléments nécessaires.
### **1. GET /**

Le client demande le document HTML principal de l’application.
### **2. Réponse : index.html**

Le serveur renvoie la page HTML, qui sera ensuite analysée par le navigateur.

Pendant cette phase d’analyse, le navigateur détecte les ressources externes :

### **3. GET /static/style.css**

Requête visant à récupérer la feuille de style CSS. 

### **4. GET /static/script.js**

Requête destinée au fichier JavaScript.

### **5. Réponse : CSS + JS**

Le serveur transmet ces fichiers, permettant à l’interface de s’afficher correctement et au script de s’exécuter.

---

## 2. Premier appel pour récupérer la valeur du compteur

Une fois script.js chargé, il envoie automatiquement une première requête au serveur :

### **6. fetch("/compteur")**

Le navigateur demande la valeur actuelle du compteur
### **7. Réponse JSON**

Le serveur renvoie une réponse sous forme de JSON :

{ "compteur": X }

Le navigateur met alors à jour le compteur affiché à l’écran.
---

## 3. Mise en place du Polling (répétition toutes les 5 secondes)

Le script JavaScript met ensuite en place un intervalle régulier :
setInterval(refreshCounter, 5000);
Ainsi, toutes les 5 secondes :

### **8. fetch("/compteur") (Polling)**

Le client renvoie une nouvelle requête vers /compteur.

### **9. Réponse JSON mise à jour**

Le serveur renvoie la valeur actualisée du compteur.
Le navigateur rafraîchit immédiatement l’affichage.
---

## Résumé du Polling

*Le client interroge le serveur à intervalles réguliers pour obtenir les données mises à jour.

*Le serveur ne peut pas envoyer d’information spontanément, il répond uniquement aux requêtes.

*La fréquence de mise à jour dépend d’un délai fixe (ici : 5 secondes).

*La technique est simple à implémenter, mais elle n’est pas instantanée et génère un volume important de requêtes.
