from django.contrib import admin

from .models import Utilisateur


@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'telephone', 'date_inscription')
    search_fields = ('username', 'email', 'telephone')
    list_filter = ('role',)
