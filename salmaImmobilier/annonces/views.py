"""
Vues pour la gestion des annonces immobilières
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
import json

from .models import Annonce, Image
from .forms import AnnonceForm, ImageFormSet, RechercheForm
from visites.forms import DemandeVisiteForm


def liste_annonces(request):
    """
    Page d'accueil + liste des annonces avec recherche et filtres.
    """
    form = RechercheForm(request.GET or None)
    annonces = Annonce.objects.filter(statut=Annonce.ACTIVE).prefetch_related('images')

    if form.is_valid():
        data = form.cleaned_data

        # Recherche textuelle (ville + titre + description)
        if data.get('q'):
            q = data['q']
            annonces = annonces.filter(
                Q(titre__icontains=q) |
                Q(ville__icontains=q) |
                Q(description__icontains=q)
            )

        # Filtres
        if data.get('type_bien'):
            annonces = annonces.filter(type_bien=data['type_bien'])
        if data.get('type_transaction'):
            annonces = annonces.filter(type_transaction=data['type_transaction'])
        if data.get('prix_min'):
            annonces = annonces.filter(prix__gte=data['prix_min'])
        if data.get('prix_max'):
            annonces = annonces.filter(prix__lte=data['prix_max'])
        if data.get('surface_min'):
            annonces = annonces.filter(surface__gte=data['surface_min'])
        if data.get('surface_max'):
            annonces = annonces.filter(surface__lte=data['surface_max'])

        # Tri
        tri = data.get('tri', '-date_publication')
        annonces = annonces.order_by(tri or '-date_publication')
    else:
        annonces = annonces.order_by('-date_publication')

    # Pagination
    paginator = Paginator(annonces, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Villes disponibles pour la datalist
    villes = Annonce.objects.filter(
        statut=Annonce.ACTIVE
    ).values_list('ville', flat=True).distinct().order_by('ville')

    # Favoris de l'utilisateur connecté
    favoris_ids = []
    if request.user.is_authenticated:
        from favoris.models import Favori
        favoris_ids = list(
            Favori.objects.filter(utilisateur=request.user).values_list('annonce_id', flat=True)
        )

    context = {
        'form': form,
        'page_obj': page_obj,
        'total': annonces.count(),
        'villes': villes,
        'favoris_ids': [str(fid) for fid in favoris_ids],
    }
    return render(request, 'annonces/liste.html', context)


def detail_annonce(request, slug):
    """Vue détaillée d'une annonce"""
    annonce = get_object_or_404(Annonce, slug=slug, statut=Annonce.ACTIVE)

    # Incrémenter le compteur de vues
    Annonce.objects.filter(pk=annonce.pk).update(vues=annonce.vues + 1)

    # Formulaire de demande de visite
    visite_form = DemandeVisiteForm()

    # Annonces similaires
    similaires = Annonce.objects.filter(
        statut=Annonce.ACTIVE,
        ville=annonce.ville,
        type_bien=annonce.type_bien
    ).exclude(pk=annonce.pk)[:3]

    # Est en favori ?
    est_favori = False
    if request.user.is_authenticated:
        from favoris.models import Favori
        est_favori = Favori.objects.filter(
            utilisateur=request.user, annonce=annonce
        ).exists()

    context = {
        'annonce': annonce,
        'images': annonce.images.all(),
        'visite_form': visite_form,
        'similaires': similaires,
        'est_favori': est_favori,
    }
    return render(request, 'annonces/detail.html', context)


@login_required
def creer_annonce(request):
    """Vue de création d'une annonce (propriétaires uniquement)"""
    if not request.user.est_proprietaire:
        messages.error(request, "Seuls les propriétaires peuvent publier des annonces.")
        return redirect('annonces:liste')

    if request.method == 'POST':
        form = AnnonceForm(request.POST)
        image_formset = ImageFormSet(request.POST, request.FILES)

        if form.is_valid() and image_formset.is_valid():
            annonce = form.save(commit=False)
            annonce.proprietaire = request.user
            annonce.save()

            # Sauvegarder les images
            images = image_formset.save(commit=False)
            for i, image in enumerate(images):
                image.annonce = annonce
                if i == 0 and not any(img.principale for img in images):
                    image.principale = True
                image.save()

            messages.success(request, f"Annonce '{annonce.titre}' publiée avec succès !")
            return redirect('annonces:detail', slug=annonce.slug)
        else:
            messages.error(request, "Veuillez corriger les erreurs.")
    else:
        form = AnnonceForm()
        image_formset = ImageFormSet()

    return render(request, 'annonces/form_annonce.html', {
        'form': form,
        'image_formset': image_formset,
        'action': 'Publier',
        'titre_page': 'Publier une annonce',
    })


@login_required
def modifier_annonce(request, slug):
    """Vue de modification d'une annonce"""
    annonce = get_object_or_404(Annonce, slug=slug, proprietaire=request.user)

    if request.method == 'POST':
        form = AnnonceForm(request.POST, instance=annonce)
        image_formset = ImageFormSet(request.POST, request.FILES, instance=annonce)

        if form.is_valid() and image_formset.is_valid():
            form.save()
            image_formset.save()
            messages.success(request, "Annonce modifiée avec succès.")
            return redirect('annonces:detail', slug=annonce.slug)
        else:
            messages.error(request, "Veuillez corriger les erreurs.")
    else:
        form = AnnonceForm(instance=annonce)
        image_formset = ImageFormSet(instance=annonce)

    return render(request, 'annonces/form_annonce.html', {
        'form': form,
        'image_formset': image_formset,
        'annonce': annonce,
        'action': 'Modifier',
        'titre_page': f'Modifier : {annonce.titre}',
    })


@login_required
@require_POST
def supprimer_annonce(request, slug):
    """Suppression d'une annonce"""
    annonce = get_object_or_404(Annonce, slug=slug, proprietaire=request.user)
    titre = annonce.titre
    annonce.delete()
    messages.success(request, f"L'annonce '{titre}' a été supprimée.")
    return redirect('accounts:profil')


@login_required
def mes_annonces(request):
    """Liste des annonces du propriétaire connecté"""
    if not request.user.est_proprietaire:
        return redirect('annonces:liste')

    annonces = Annonce.objects.filter(
        proprietaire=request.user
    ).prefetch_related('images').order_by('-date_publication')

    return render(request, 'annonces/mes_annonces.html', {'annonces': annonces})


def carte(request):
    """Vue de la carte interactive Leaflet.js"""
    annonces = Annonce.objects.filter(
        statut=Annonce.ACTIVE
    ).prefetch_related('images')

    # Données JSON pour Leaflet
    markers = []
    for a in annonces:
        if a.latitude and a.longitude:
            img = a.get_image_principale()
            markers.append({
                'id': str(a.id),
                'titre': a.titre,
                'prix': float(a.prix),
                'ville': a.ville,
                'type_bien': a.get_type_bien_display(),
                'surface': float(a.surface),
                'lat': a.latitude,
                'lng': a.longitude,
                'slug': a.slug,
                'image': img.url.url if img else '',
            })

    return render(request, 'annonces/carte.html', {
        'markers_json': json.dumps(markers),
        'annonces': annonces,
    })


def api_geocode(request):
    """
    API interne : géocoder une ville via Nominatim (OpenStreetMap)
    Retourne lat/lng pour placement sur la carte
    """
    import urllib.request
    import urllib.parse

    ville = request.GET.get('ville', '')
    if not ville:
        return JsonResponse({'error': 'Ville manquante'}, status=400)

    url = (
        f"https://nominatim.openstreetmap.org/search"
        f"?q={urllib.parse.quote(ville + ', Maroc')}"
        f"&format=json&limit=1"
    )
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'ImmoHub/1.0'})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
        if data:
            return JsonResponse({'lat': float(data[0]['lat']), 'lng': float(data[0]['lon'])})
        return JsonResponse({'error': 'Ville non trouvée'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def erreur_404(request, exception):
    return render(request, '404.html', status=404)

def erreur_500(request):
    return render(request, '500.html', status=500)
