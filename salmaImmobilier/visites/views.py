"""
Vues pour les demandes de visite
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

from .models import DemandeVisite
from .forms import DemandeVisiteForm
from annonces.models import Annonce


@login_required
def envoyer_demande(request, annonce_slug):
    """Envoi d'une demande de visite pour une annonce"""
    annonce = get_object_or_404(Annonce, slug=annonce_slug, statut=Annonce.ACTIVE)

    # Un propriétaire ne peut pas demander à visiter sa propre annonce
    if request.user == annonce.proprietaire:
        messages.error(request, "Vous ne pouvez pas demander à visiter votre propre annonce.")
        return redirect('annonces:detail', slug=annonce.slug)

    if request.method == 'POST':
        form = DemandeVisiteForm(request.POST)
        if form.is_valid():
            demande = form.save(commit=False)
            demande.visiteur = request.user
            demande.annonce = annonce
            demande.save()

            # Notification par email au propriétaire
            try:
                send_mail(
                    subject=f"[ImmoHub] Nouvelle demande de visite – {annonce.titre}",
                    message=f"""Bonjour {annonce.proprietaire.nom},

{request.user.nom} souhaite visiter votre annonce : {annonce.titre}

Date souhaitée : {demande.date_souhaitee}
Heure : {demande.heure_souhaitee or 'Non précisée'}
Contact : {demande.telephone_contact or request.user.telephone or 'Non fourni'}
Email : {request.user.email}

Message :
{demande.message}

Connectez-vous sur ImmoHub pour gérer cette demande.
""",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[annonce.proprietaire.email],
                    fail_silently=True,
                )
            except Exception:
                pass  # L'email est optionnel, on ne bloque pas

            messages.success(
                request,
                f"Votre demande de visite a été envoyée au propriétaire. "
                f"Vous recevrez une réponse prochainement."
            )
            return redirect('annonces:detail', slug=annonce.slug)
        else:
            messages.error(request, "Veuillez corriger les erreurs.")
    else:
        form = DemandeVisiteForm()

    return render(request, 'visites/demande_visite.html', {
        'form': form,
        'annonce': annonce,
    })


@login_required
def mes_demandes(request):
    """Historique des demandes de visite du visiteur"""
    demandes = DemandeVisite.objects.filter(
        visiteur=request.user
    ).select_related('annonce', 'annonce__proprietaire').prefetch_related(
        'annonce__images'
    ).order_by('-date_envoi')

    return render(request, 'visites/mes_demandes.html', {'demandes': demandes})


@login_required
def demandes_recues(request):
    """Liste des demandes reçues pour les annonces du propriétaire"""
    if not request.user.est_proprietaire:
        messages.error(request, "Accès réservé aux propriétaires.")
        return redirect('annonces:liste')

    demandes = DemandeVisite.objects.filter(
        annonce__proprietaire=request.user
    ).select_related('visiteur', 'annonce').order_by('-date_envoi')

    return render(request, 'visites/demandes_recues.html', {'demandes': demandes})


@login_required
def repondre_demande(request, pk):
    """Le propriétaire répond à une demande de visite"""
    demande = get_object_or_404(
        DemandeVisite, pk=pk, annonce__proprietaire=request.user
    )

    if request.method == 'POST':
        statut = request.POST.get('statut')
        reponse = request.POST.get('reponse', '')

        if statut in [DemandeVisite.ACCEPTEE, DemandeVisite.REFUSEE]:
            demande.statut = statut
            demande.reponse_proprietaire = reponse
            demande.date_reponse = timezone.now()
            demande.save()

            # Notifier le visiteur
            try:
                statut_label = "acceptée" if statut == DemandeVisite.ACCEPTEE else "refusée"
                send_mail(
                    subject=f"[ImmoHub] Votre demande de visite a été {statut_label}",
                    message=f"""Bonjour {demande.visiteur.nom},

Votre demande de visite pour l'annonce « {demande.annonce.titre} » a été {statut_label}.

{f"Message du propriétaire : {reponse}" if reponse else ""}

Connectez-vous sur ImmoHub pour voir les détails.
""",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[demande.visiteur.email],
                    fail_silently=True,
                )
            except Exception:
                pass

            messages.success(request, f"Réponse envoyée : demande {statut_label}.")
        return redirect('visites:demandes_recues')

    return render(request, 'visites/repondre_demande.html', {'demande': demande})
