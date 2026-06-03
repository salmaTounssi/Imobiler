"""
Vues d'authentification : inscription, connexion, déconnexion, profil
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .forms import InscriptionForm, ConnexionForm, ProfilForm
from .models import Utilisateur


def inscription(request):
    """Vue d'inscription d'un nouvel utilisateur"""
    if request.user.is_authenticated:
        return redirect('annonces:liste')

    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Bienvenue {user.nom} ! Votre compte a été créé avec succès."
            )
            return redirect('annonces:liste')
        else:
            messages.error(request, "Veuillez corriger les erreurs ci-dessous.")
    else:
        form = InscriptionForm()

    return render(request, 'accounts/inscription.html', {'form': form})


def connexion(request):
    """Vue de connexion"""
    if request.user.is_authenticated:
        return redirect('annonces:liste')

    if request.method == 'POST':
        form = ConnexionForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bon retour, {user.nom} !")
            next_url = request.GET.get('next', 'annonces:liste')
            return redirect(next_url)
        else:
            messages.error(request, "Email ou mot de passe incorrect.")
    else:
        form = ConnexionForm()

    return render(request, 'accounts/connexion.html', {'form': form})


@require_http_methods(["POST"])
def deconnexion(request):
    """Vue de déconnexion"""
    logout(request)
    messages.info(request, "Vous avez été déconnecté.")
    return redirect('annonces:liste')


@login_required
def profil(request):
    """Vue du profil utilisateur"""
    if request.method == 'POST':
        form = ProfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil mis à jour avec succès.")
            return redirect('accounts:profil')
    else:
        form = ProfilForm(instance=request.user)

    # Données selon le rôle
    context = {'form': form}
    if request.user.est_proprietaire:
        from annonces.models import Annonce
        context['mes_annonces'] = Annonce.objects.filter(
            proprietaire=request.user
        ).prefetch_related('images')[:5]
        from visites.models import DemandeVisite
        context['demandes_recues'] = DemandeVisite.objects.filter(
            annonce__proprietaire=request.user
        ).select_related('visiteur', 'annonce')[:5]
    if request.user.est_visiteur:
        context['mes_favoris_count'] = request.user.favoris.count()
        from visites.models import DemandeVisite
        context['mes_demandes'] = DemandeVisite.objects.filter(
            visiteur=request.user
        ).select_related('annonce')[:5]

    return render(request, 'accounts/profil.html', context)
