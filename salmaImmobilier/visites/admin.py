"""Admin pour les demandes de visite"""
from django.contrib import admin
from .models import DemandeVisite


@admin.register(DemandeVisite)
class DemandeVisiteAdmin(admin.ModelAdmin):
    list_display = ['visiteur', 'annonce', 'date_souhaitee', 'statut', 'date_envoi']
    list_filter = ['statut', 'date_envoi']
    search_fields = ['visiteur__nom', 'annonce__titre']
    readonly_fields = ['date_envoi', 'date_reponse']
