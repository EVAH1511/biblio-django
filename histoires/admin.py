from django.contrib import admin

from .models import (
    Histoire,
    Chapitre,
    Commentaire,
    Like,
    HistoireSauvegardee
)


@admin.register(Histoire)
class HistoireAdmin(admin.ModelAdmin):

    list_display = (
        "titre",
        "auteur",
        "date_creation",
    )

    search_fields = (
        "titre",
        "description",
    )



@admin.register(Chapitre)
class ChapitreAdmin(admin.ModelAdmin):

    list_display = (
        "titre",
        "histoire",
        "date_creation",
    )

    search_fields = (
        "titre",
        "contenu",
    )



@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):

    list_display = (
        "histoire",
        "auteur",
        "date_creation",
    )

    search_fields = (
        "contenu",
        "auteur__username",
    )



@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):

    list_display = (
        "histoire",
        "utilisateur",
        "date_creation",
    )



@admin.register(HistoireSauvegardee)
class HistoireSauvegardeeAdmin(admin.ModelAdmin):

    list_display = (
        "histoire",
        "utilisateur",
        "date_sauvegarde",
    )