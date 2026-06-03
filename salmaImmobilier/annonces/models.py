"""
Modèles pour la gestion des annonces immobilières
"""
from django.db import models
from django.conf import settings
from django.utils.text import slugify
import uuid


class Annonce(models.Model):
    """Modèle représentant une annonce immobilière"""

    # Types de biens
    APPARTEMENT = 'APPARTEMENT'
    MAISON = 'MAISON'
    VILLA = 'VILLA'
    STUDIO = 'STUDIO'
    BUREAU = 'BUREAU'
    COMMERCE = 'COMMERCE'
    TERRAIN = 'TERRAIN'

    TYPE_BIEN_CHOICES = [
        (APPARTEMENT, 'Appartement'),
        (MAISON, 'Maison'),
        (VILLA, 'Villa'),
        (STUDIO, 'Studio'),
        (BUREAU, 'Bureau'),
        (COMMERCE, 'Local commercial'),
        (TERRAIN, 'Terrain'),
    ]

    # Types de transaction
    LOCATION = 'LOCATION'
    VENTE = 'VENTE'

    TYPE_TRANSACTION_CHOICES = [
        (LOCATION, 'Location'),
        (VENTE, 'Vente'),
    ]

    # Statuts
    ACTIVE = 'ACTIVE'
    INACTIVE = 'INACTIVE'
    VENDUE = 'VENDUE'

    STATUT_CHOICES = [
        (ACTIVE, 'Active'),
        (INACTIVE, 'Inactive'),
        (VENDUE, 'Vendue/Louée'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    titre = models.CharField(max_length=200, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    prix = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Prix (MAD)")
    ville = models.CharField(max_length=100, verbose_name="Ville")
    adresse = models.CharField(max_length=300, blank=True, verbose_name="Adresse")
    surface = models.DecimalField(
        max_digits=8, decimal_places=2, verbose_name="Surface (m²)"
    )
    nb_chambres = models.PositiveIntegerField(default=0, verbose_name="Chambres")
    nb_salles_bain = models.PositiveIntegerField(default=0, verbose_name="Salles de bain")
    type_bien = models.CharField(
        max_length=20, choices=TYPE_BIEN_CHOICES,
        default=APPARTEMENT, verbose_name="Type de bien"
    )
    type_transaction = models.CharField(
        max_length=20, choices=TYPE_TRANSACTION_CHOICES,
        default=LOCATION, verbose_name="Type de transaction"
    )
    statut = models.CharField(
        max_length=20, choices=STATUT_CHOICES,
        default=ACTIVE, verbose_name="Statut"
    )

    # Caractéristiques
    meuble = models.BooleanField(default=False, verbose_name="Meublé")
    parking = models.BooleanField(default=False, verbose_name="Parking")
    piscine = models.BooleanField(default=False, verbose_name="Piscine")
    ascenseur = models.BooleanField(default=False, verbose_name="Ascenseur")
    terrasse = models.BooleanField(default=False, verbose_name="Terrasse")

    # Géolocalisation
    latitude = models.FloatField(null=True, blank=True, verbose_name="Latitude")
    longitude = models.FloatField(null=True, blank=True, verbose_name="Longitude")

    # Relations
    proprietaire = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='annonces',
        verbose_name="Propriétaire"
    )

    # Métadonnées
    slug = models.SlugField(max_length=250, blank=True, unique=True)
    date_publication = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    vues = models.PositiveIntegerField(default=0, verbose_name="Nombre de vues")

    class Meta:
        verbose_name = "Annonce"
        verbose_name_plural = "Annonces"
        ordering = ['-date_publication']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f"{self.titre}-{self.ville}")
            slug = base_slug
            counter = 1
            while Annonce.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.titre} - {self.ville} ({self.prix} MAD)"

    def get_image_principale(self):
        """Retourne la première image de l'annonce"""
        img = self.images.filter(principale=True).first()
        if not img:
            img = self.images.first()
        return img

    @property
    def nb_favoris(self):
        return self.favoris_set.count()


class Image(models.Model):
    """Images associées à une annonce"""

    annonce = models.ForeignKey(
        Annonce,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name="Annonce"
    )
    url = models.ImageField(
        upload_to='annonces/%Y/%m/',
        verbose_name="Image"
    )
    principale = models.BooleanField(default=False, verbose_name="Image principale")
    ordre = models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")
    date_upload = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Image"
        verbose_name_plural = "Images"
        ordering = ['-principale', 'ordre']

    def __str__(self):
        return f"Image de {self.annonce.titre}"
