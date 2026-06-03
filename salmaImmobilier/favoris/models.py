"""
Modèle Favoris : lien entre un visiteur et une annonce
"""
from django.db import models
from django.conf import settings
from annonces.models import Annonce


class Favori(models.Model):
    """Un visiteur peut mettre une annonce en favori"""

    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='favoris',
        verbose_name="Utilisateur"
    )
    annonce = models.ForeignKey(
        Annonce,
        on_delete=models.CASCADE,
        related_name='favoris_set',
        verbose_name="Annonce"
    )
    date_ajout = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Favori"
        verbose_name_plural = "Favoris"
        unique_together = ('utilisateur', 'annonce')  # Pas de doublon
        ordering = ['-date_ajout']

    def __str__(self):
        return f"{self.utilisateur.nom} ❤ {self.annonce.titre}"
