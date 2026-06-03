"""
Administration Django pour les annonces et images
"""
from django.contrib import admin
from .models import Annonce, Image


class ImageInline(admin.TabularInline):
    model = Image
    extra = 1
    fields = ['url', 'principale', 'ordre']


@admin.register(Annonce)
class AnnonceAdmin(admin.ModelAdmin):
    list_display = ['titre', 'ville', 'prix', 'type_bien', 'type_transaction', 'statut', 'proprietaire', 'date_publication', 'vues']
    list_filter = ['statut', 'type_bien', 'type_transaction', 'ville']
    search_fields = ['titre', 'ville', 'description', 'proprietaire__nom']
    prepopulated_fields = {'slug': ('titre', 'ville')}
    readonly_fields = ['date_publication', 'date_modification', 'vues', 'slug']
    inlines = [ImageInline]
    ordering = ['-date_publication']

    fieldsets = (
        ('Informations principales', {
            'fields': ('titre', 'slug', 'description', 'proprietaire')
        }),
        ('Localisation', {
            'fields': ('ville', 'adresse', 'latitude', 'longitude')
        }),
        ('Caractéristiques', {
            'fields': ('type_bien', 'type_transaction', 'prix', 'surface', 'nb_chambres', 'nb_salles_bain')
        }),
        ('Équipements', {
            'fields': ('meuble', 'parking', 'piscine', 'ascenseur', 'terrasse')
        }),
        ('Statut & Métadonnées', {
            'fields': ('statut', 'vues', 'date_publication', 'date_modification')
        }),
    )


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['annonce', 'principale', 'ordre', 'date_upload']
    list_filter = ['principale']
