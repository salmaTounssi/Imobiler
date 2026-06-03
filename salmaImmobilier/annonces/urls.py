"""URLs de l'app annonces"""
from django.urls import path
from . import views

app_name = 'annonces'

urlpatterns = [
    path('', views.liste_annonces, name='liste'),
    path('carte/', views.carte, name='carte'),
    path('publier/', views.creer_annonce, name='creer'),
    path('mes-annonces/', views.mes_annonces, name='mes_annonces'),
    # API interne
    path('api/geocode/', views.api_geocode, name='api_geocode'),
    # Dynamic paths
    path('<slug:slug>/', views.detail_annonce, name='detail'),
    path('<slug:slug>/modifier/', views.modifier_annonce, name='modifier'),
    path('<slug:slug>/supprimer/', views.supprimer_annonce, name='supprimer'),
]
