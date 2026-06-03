"""URLs de l'app favoris"""
from django.urls import path
from . import views

app_name = 'favoris'

urlpatterns = [
    path('', views.mes_favoris, name='liste'),
    path('toggle/<uuid:annonce_id>/', views.toggle_favori, name='toggle'),
]
