// Polling Counter App - maha sabbar

// Fonction pour mettre à jour le compteur depuis l'API
function refreshCounter() {
  fetch("/compteur")
    .then(res => res.json())
    .then(data => {
      document.getElementById("counter").textContent = data.compteur;
      updateMessage(data.compteur);
    });
}

// Mise à jour du message
function updateMessage(value) {
  document.getElementById("message").textContent =
    "Le compteur est actuellement à : " + value;
}

// Polling : rafraîchissement toutes les 5 secondes
setInterval(refreshCounter, 5000);

// Premier chargement
refreshCounter();

// Bouton +
document.getElementById("plus").addEventListener("click", () => {
  fetch("/increment", { method: "POST" })
    .then(res => res.json())
    .then(data => {
      document.getElementById("counter").textContent = data.compteur;
      updateMessage(data.compteur);
    });
});

// Bouton -
document.getElementById("minus").addEventListener("click", () => {
  fetch("/decrement", { method: "POST" })
    .then(res => res.json())
    .then(data => {
      document.getElementById("counter").textContent = data.compteur;
      updateMessage(data.compteur);
    });
});
