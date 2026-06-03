# ImmoHub - Plateforme de Location et Vente Immobilière

Une application web complète développée avec Django pour la gestion d'annonces immobilières.

## 🌟 Fonctionnalités

### Visiteurs
- Recherche d'annonces avec filtres avancés (prix, surface, type de bien, etc.)
- Carte interactive Leaflet.js pour visualiser les biens
- Système de favoris
- Demande de visite avec choix de date et heure
- Inscription et gestion de profil

### Propriétaires
- Tableau de bord dédié
- Publication d'annonces avec upload d'images multiples
- Modification et suppression de ses annonces
- Gestion des demandes de visite reçues (Accepter/Refuser)
- Notifications par email lors d'une demande

### Administrateur
- Accès complet à l'interface d'administration Django
- Gestion des utilisateurs, annonces, favoris et demandes

## 🛠 Stack Technique
- **Backend** : Django 4.2+, Python 3
- **Frontend** : HTML5, CSS3, JavaScript (Vanilla), Bootstrap 5, Bootstrap Icons
- **Base de données** : PostgreSQL
- **Cartographie** : Leaflet.js + API Nominatim (OpenStreetMap)
- **Authentification** : Système d'auth Django + modèle utilisateur personnalisé
- **Images** : Pillow (gestion d'upload)

## 🚀 Installation locale

1. **Cloner le projet ou naviguer dans le dossier**
   ```bash
   cd salmaImmobilier
   ```

2. **Créer et activer un environnement virtuel**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows : venv\Scripts\activate
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configuration de la base de données PostgreSQL**
   Assurez-vous d'avoir PostgreSQL installé et en cours d'exécution.
   Créez une base de données nommée `immobilier_db`.
   Si vous utilisez un autre nom/utilisateur, modifiez le fichier `.env`.

5. **Appliquer les migrations**
   ```bash
   python manage.py makemigrations accounts annonces favoris visites
   python manage.py migrate
   ```

6. **Créer un super utilisateur (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Lancer le serveur de développement**
   ```bash
   python manage.py runserver
   ```
   Rendez-vous sur `http://127.0.0.1:8000`

## 📧 Configuration des Emails (Optionnel)
Pour tester l'envoi de notifications par email (lors des demandes de visite), modifiez les informations dans le fichier `.env` :
```env
EMAIL_HOST_USER=votre.email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_application_google
```

## 📐 Architecture MVT
- `accounts/` : Gestion des utilisateurs (Visiteur/Propriétaire) et authentification
- `annonces/` : Cœur de l'application (Biens, Images, Carte, Recherche)
- `favoris/` : Sauvegarde des annonces par les visiteurs
- `visites/` : Workflow des demandes de visite entre visiteur et propriétaire
