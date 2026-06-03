"""
Vues pour la gestion des favoris
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import Favori
from annonces.models import Annonce


@login_required
def mes_favoris(request):
    """Page 'Mes favoris' pour le visiteur connecté"""
    favoris = Favori.objects.filter(
        utilisateur=request.user
    ).select_related('annonce').prefetch_related('annonce__images').order_by('-date_ajout')

    return render(request, 'favoris/mes_favoris.html', {'favoris': favoris})


@login_required
@require_POST
def toggle_favori(request, annonce_id):
    """
    Ajouter / retirer une annonce des favoris (appel AJAX).
    Retourne JSON avec le nouvel état.
    """
    annonce = get_object_or_404(Annonce, pk=annonce_id)
    favori, created = Favori.objects.get_or_create(
        utilisateur=request.user,
        annonce=annonce
    )

    if not created:
        # Déjà en favori → on supprime
        favori.delete()
        return JsonResponse({'status': 'removed', 'message': 'Retiré des favoris'})
    else:
        return JsonResponse({'status': 'added', 'message': 'Ajouté aux favoris'})
