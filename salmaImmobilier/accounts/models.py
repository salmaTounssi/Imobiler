"""
Modèle utilisateur personnalisé avec gestion des rôles
"""
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models


class UtilisateurManager(BaseUserManager):
    """Manager personnalisé pour le modèle Utilisateur"""

    def create_user(self, email, nom, password=None, **extra_fields):
        if not email:
            raise ValueError("L'adresse email est obligatoire")
        email = self.normalize_email(email)
        user = self.model(email=email, nom=nom, **extra_fields)
        user.set_password(password)  # hashage bcrypt via Django
        user.save(using=self._db)
        return user

    def create_superuser(self, email, nom, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', Utilisateur.ADMIN)
        return self.create_user(email, nom, password, **extra_fields)


class Utilisateur(AbstractBaseUser, PermissionsMixin):
    """
    Modèle utilisateur personnalisé.
    Remplace le modèle User de Django par défaut.
    """

    # Rôles disponibles
    PROPRIETAIRE = 'PROPRIETAIRE'
    VISITEUR = 'VISITEUR'
    ADMIN = 'ADMIN'

    ROLE_CHOICES = [
        (PROPRIETAIRE, 'Propriétaire'),
        (VISITEUR, 'Visiteur'),
        (ADMIN, 'Administrateur'),
    ]

    nom = models.CharField(max_length=150, verbose_name="Nom complet")
    email = models.EmailField(unique=True, verbose_name="Adresse email")
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=VISITEUR,
        verbose_name="Rôle"
    )
    telephone = models.CharField(max_length=20, blank=True, verbose_name="Téléphone")
    photo_profil = models.ImageField(
        upload_to='profils/', blank=True, null=True,
        verbose_name="Photo de profil"
    )
    date_inscription = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UtilisateurManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nom']

    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
        ordering = ['-date_inscription']

    def __str__(self):
        return f"{self.nom} ({self.get_role_display()})"

    @property
    def est_proprietaire(self):
        return self.role in [self.PROPRIETAIRE, self.ADMIN]

    @property
    def est_visiteur(self):
        return self.role in [self.VISITEUR, self.ADMIN]
