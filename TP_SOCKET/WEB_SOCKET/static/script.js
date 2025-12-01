

// Connexion au WebSocket
const socket = new WebSocket("ws://127.0.0.1:8000/ws");

// Quand la connexion est établie
socket.onopen = () => {
    console.log("✔ WebSocket connecté");
};

// Gestion des erreurs WebSocket
socket.onerror = () => {
    console.log("❌ Erreur WebSocket");
};

// Déconnexion WebSocket
socket.onclose = () => {
    console.log("⚠ WebSocket déconnecté");
};

// Mise à jour en temps réel reçue du serveur
socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    updateUI(data.compteur);
};


/* ==========================================
   Fetch initial : récupérer la valeur au début
   ========================================== */
fetch("/compteur")
  .then(res => res.json())
  .then(data => {
      updateUI(data.compteur);
  });


/* ==========================================
    Gestion des boutons
   ========================================== */
document.getElementById("plus").addEventListener("click", () => {
    fetch("/increment", { method: "POST" });
});

document.getElementById("minus").addEventListener("click", () => {
    fetch("/decrement", { method: "POST" });
});


/* ==========================================
   Fonction de mise à jour UI (effet futuriste)
   ========================================== */
function updateUI(value) {
    const counter = document.getElementById("counter");
    const message = document.getElementById("message");

    // Mettre à jour la valeur du compteur
    counter.textContent = value;
    message.textContent = "Le compteur est actuellement à : " + value;

    // Petite animation futuriste à chaque changement
    counter.style.transform = "scale(1.15)";
    counter.style.filter = "brightness(1.6)";

    setTimeout(() => {
        counter.style.transform = "scale(1)";
        counter.style.filter = "brightness(1)";
    }, 150);
}
