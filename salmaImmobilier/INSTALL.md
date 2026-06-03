# Guide d'Installation et d'Exécution : ImmoHub 🚀

Ce guide vous explique étape par étape comment configurer et lancer la plateforme **ImmoHub** sur un nouvel ordinateur.

---

## 📋 Prérequis

Avant de commencer, assurez-vous que les logiciels suivants sont installés sur le PC :
1. **Python** (version 3.10 ou supérieure) : [Télécharger Python](https://www.python.org/downloads/)
2. **PostgreSQL** : [Télécharger PostgreSQL](https://www.postgresql.org/download/)

---

## ⚙️ Étape 1 : Récupérer le projet


cd salmaImmobilier
```

Sinon, copiez simplement le dossier complet `salmaImmobilier` sur le nouvel ordinateur et ouvrez un terminal à l'intérieur de ce dossier.

---

## 🐍 Étape 2 : Créer l'environnement virtuel

Pour éviter les conflits de dépendances, il est indispensable d'utiliser un environnement virtuel.

1. **Créer l'environnement virtuel :**
   ```bash
   python -m venv venv
   ```
   *(Sur Mac/Linux, utilisez `python3` au lieu de `python`)*

2. **Activer l'environnement virtuel :**
   - Sur **Windows** : 
     ```bash
     venv\Scripts\activate
     ```
   - Sur **Mac/Linux** : 
     ```bash
     source venv/bin/activate
     ```
   *(Vous devriez voir `(venv)` apparaître au début de votre ligne de commande)*

3. **Installer les dépendances du projet :**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🗄️ Étape 3 : Configuration de la Base de Données (PostgreSQL)

Le projet utilise PostgreSQL. Vous devez créer une base de données locale pour que Django puisse s'y connecter.

1. Ouvrez l'outil **pgAdmin** ou le terminal SQL (`psql`).
2. Créez une nouvelle base de données nommée `immobilier_db` :
   ```sql
   CREATE DATABASE immobilier_db;
   ```
3. Vérifiez vos identifiants PostgreSQL (généralement, l'utilisateur par défaut est `postgres`).

---

## 🔑 Étape 4 : Variables d'environnement (.env)

À la racine du projet (au même niveau que `manage.py`), assurez-vous d'avoir un fichier nommé `.env`. Si ce n'est pas le cas, créez-le et ajoutez ceci :

```env
SECRET_KEY=django-insecure-immobilier-secret-key-changez-moi-en-production-2024
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Remplacez par VOS identifiants PostgreSQL locaux
DB_NAME=immobilier_db
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe_postgres
DB_HOST=localhost
DB_PORT=5432

# Optionnel : Configuration Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=votre.email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_app
EMAIL_USE_TLS=True
DEFAULT_FROM_EMAIL=ImmoHub <votre.email@gmail.com>
```
**⚠️ Important :** Modifiez `DB_USER` et `DB_PASSWORD` selon l'installation PostgreSQL de ce nouveau PC.

---

## 🏗️ Étape 5 : Initialiser la Base de Données

Maintenant que la base de données est configurée, appliquez l'architecture de Django :

1. **Générer les tables (Migrations) :**
   ```bash
   python manage.py migrate
   ```
   *(Sur Mac/Linux, utilisez `python3`)*

2. **Créer un compte Administrateur :**
   ```bash
   python manage.py createsuperuser
   ```
   *(Suivez les instructions pour définir un email et un mot de passe)*

---

## 🚀 Étape 6 : Lancer le projet !

Il ne reste plus qu'à démarrer le serveur :

```bash
python manage.py runserver
```

**Accédez au site :**
- Plateforme publique : 👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)
- Interface d'Administration : 👉 [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)

🎉 **Félicitations, le projet tourne parfaitement sur la nouvelle machine !**
