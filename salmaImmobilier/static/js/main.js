document.addEventListener('DOMContentLoaded', function() {
    // Disparition automatique des messages flash
    const alerts = document.querySelectorAll('.messages-container .alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Gestion des favoris (AJAX)
    const favoriBtns = document.querySelectorAll('.toggle-favori');
    favoriBtns.forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            
            const annonceId = this.dataset.id;
            const icon = this.querySelector('i');
            
            // Récupérer le token CSRF
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value 
                            || getCookie('csrftoken');
            
            if(!csrfToken) {
                alert("Vous devez être connecté pour ajouter aux favoris.");
                window.location.href = '/accounts/connexion/';
                return;
            }

            fetch(`/favoris/toggle/${annonceId}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                    'Content-Type': 'application/json'
                }
            })
            .then(response => {
                if(response.status === 403 || response.status === 401) {
                    window.location.href = '/accounts/connexion/';
                    throw new Error('Non autorisé');
                }
                return response.json();
            })
            .then(data => {
                if (data.status === 'added') {
                    icon.classList.remove('bi-heart');
                    icon.classList.add('bi-heart-fill');
                    icon.classList.add('text-danger');
                    // Si on est sur la page détails
                    if(this.innerText.includes('Ajouter')) {
                        this.innerHTML = `<i class="bi bi-heart-fill me-2"></i>Retirer des favoris`;
                    }
                } else if (data.status === 'removed') {
                    icon.classList.remove('bi-heart-fill');
                    icon.classList.remove('text-danger');
                    icon.classList.add('bi-heart');
                    
                    if(this.innerText.includes('Retirer')) {
                        this.innerHTML = `<i class="bi bi-heart me-2"></i>Ajouter aux favoris`;
                    }
                    
                    // Si on est sur la page Mes favoris, masquer la carte
                    const card = document.getElementById(`favori-${annonceId}`);
                    if(card) {
                        card.style.display = 'none';
                    }
                }
            })
            .catch(error => console.error('Erreur:', error));
        });
    });

    // Auto-remplissage des coordonnées depuis la ville (Formulaire Annonce)
    const villeInput = document.getElementById('id_ville');
    if(villeInput && document.getElementById('id_latitude')) {
        villeInput.addEventListener('change', function() {
            const ville = this.value;
            if(ville.length > 2) {
                fetch(`/api/geocode/?ville=${encodeURIComponent(ville)}`)
                .then(r => r.json())
                .then(data => {
                    if(data.lat && data.lng) {
                        document.getElementById('id_latitude').value = data.lat;
                        document.getElementById('id_longitude').value = data.lng;
                    }
                });
            }
        });
    }
});

// Helper pour lire les cookies
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
