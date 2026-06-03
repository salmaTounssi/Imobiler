"""URLs de l'app visites"""
from django.urls import path
from . import views

app_name = 'visites'

urlpatterns = [
    path('demande/<slug:annonce_slug>/', views.envoyer_demande, name='envoyer'),
    path('mes-demandes/', views.mes_demandes, name='mes_demandes'),
    path('demandes-recues/', views.demandes_recues, name='demandes_recues'),
    path('repondre/<int:pk>/', views.repondre_demande, name='repondre'),
]
