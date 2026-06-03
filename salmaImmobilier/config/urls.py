"""
URLs principales du projet ImmoHub
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('favoris/', include('favoris.urls', namespace='favoris')),
    path('visites/', include('visites.urls', namespace='visites')),
    path('', include('annonces.urls', namespace='annonces')),
]

# Servir les fichiers médias en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Handlers d'erreurs personnalisés
handler404 = 'annonces.views.erreur_404'
handler500 = 'annonces.views.erreur_500'
