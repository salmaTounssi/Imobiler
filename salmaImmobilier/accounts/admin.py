"""
Administration Django pour les comptes utilisateurs
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur


@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    list_display = ['nom', 'email', 'role', 'telephone', 'date_inscription', 'is_active']
    list_filter = ['role', 'is_active', 'is_staff']
    search_fields = ['nom', 'email']
    ordering = ['-date_inscription']

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informations personnelles', {'fields': ('nom', 'telephone', 'photo_profil')}),
        ('Rôle et permissions', {'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Dates', {'fields': ('last_login', 'date_inscription')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nom', 'role', 'password1', 'password2'),
        }),
    )
    readonly_fields = ['date_inscription']
