"""
Modèle DemandeVisite : demandes de visite envoyées par les visiteurs
"""
from django.db import models
from django.conf import settings
from annonces.models import Annonce


class DemandeVisite(models.Model):
    """Demande de visite d'une annonce par un visiteur"""

    # Statuts de la demande
    EN_ATTENTE = 'EN_ATTENTE'
    ACCEPTEE = 'ACCEPTEE'
    REFUSEE = 'REFUSEE'
    ANNULEE = 'ANNULEE'

    STATUT_CHOICES = [
        (EN_ATTENTE, 'En attente'),
        (ACCEPTEE, 'Acceptée'),
        (REFUSEE, 'Refusée'),
        (ANNULEE, 'Annulée'),
    ]

    visiteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='demandes_visite',
        verbose_name="Visiteur"
    )
    annonce = models.ForeignKey(
        Annonce,
        on_delete=models.CASCADE,
        related_name='demandes_visite',
        verbose_name="Annonce"
    )
    message = models.TextField(verbose_name="Message")
    date_souhaitee = models.DateField(verbose_name="Date souhaitée")
    heure_souhaitee = models.TimeField(null=True, blank=True, verbose_name="Heure souhaitée")
    telephone_contact = models.CharField(
        max_length=20, blank=True, verbose_name="Téléphone de contact"
    )
    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default=EN_ATTENTE,
        verbose_name="Statut"
    )
    date_envoi = models.DateTimeField(auto_now_add=True)
    date_reponse = models.DateTimeField(null=True, blank=True)
    reponse_proprietaire = models.TextField(
        blank=True, verbose_name="Réponse du propriétaire"
    )

    class Meta:
        verbose_name = "Demande de visite"
        verbose_name_plural = "Demandes de visite"
        ordering = ['-date_envoi']

    def __str__(self):
        return f"Demande de {self.visiteur.nom} pour {self.annonce.titre}"
