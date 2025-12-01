# Fonctionnement du Polling (Client ↔ Serveur)


Le Polling est une méthode de communication où le client envoie régulièrement une requête au serveur afin de vérifier si des informations ont été mises à jour.
Dans le cadre de cette application, le navigateur interroge automatiquement le serveur toutes les 5 secondes pour récupérer la valeur la plus récente du compteur.

Le texte ci-dessous décrit en détail le déroulement de cette interaction entre le client (navigateur) et le serveur FastAPI.


---

# Chargement initial de la page (HTTP)

Lorsqu’un utilisateur accède à l’application, le navigateur réalise plusieurs requêtes pour charger les fichiers nécessaires.

1. GET /

Le client demande la page HTML principale.

2. Réponse : index.html

Le serveur envoie le fichier HTML, qui sera ensuite interprété par le navigateur.

Après analyse du code HTML, le navigateur découvre des fichiers externes à récupérer :

3. GET /static/style.css

Requête pour la feuille de style CSS.

4. GET /static/script.js

Requête pour le script JavaScript.

5. Réponse : CSS + JS

Le serveur renvoie les ressources.
La page peut maintenant s’afficher correctement et le script peut s’exécuter.
---




## 2. Premier appel pour récupérer la valeur du compteur

Une fois script.js chargé, il envoie une première requête vers le serveur :

### **6. fetch("/compteur")**

Le client demande la valeur actuelle du compteur.

### **7. Réponse JSON**

Le serveur renvoie un objet JSON contenant la valeur, par exemple :
{ "compteur": X }
Le navigateur met alors cette valeur à jour dans l’interface.
---


## 3. Mise en place du Polling (répétition toutes les 5 secondes)

Le script JavaScript installe ensuite un intervalle régulier :

setInterval(refreshCounter, 5000);


Ainsi, toutes les 5 secondes :

8. fetch("/compteur") — Polling

Le client interroge à nouveau le serveur.

9. Réponse JSON mise à jour

Le serveur renvoie la dernière valeur du compteur.
Le navigateur actualise immédiatement l’affichage.
---

## Résumé du Polling

Résumé du Polling

* Le client interroge le serveur à intervalles réguliers pour obtenir les données à jour.

* Le serveur ne peut pas notifier le client de son propre chef.

* La fréquence d’actualisation dépend d’un délai fixe (ici : 5 secondes).

* Cette approche est simple à mettre en place mais elle n’est pas en temps réel et génère beaucoup de requêtes si l’intervalle est court.