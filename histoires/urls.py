from django.urls import path
from . import views

app_name = "histoires"


urlpatterns = [

    # Liste des histoires
    path(
        "",
        views.liste_histoires,
        name="liste_histoires"
    ),


    # Créer une histoire
    path(
        "creer/",
        views.creer_histoire,
        name="creer_histoire"
    ),


    # Détail d'une histoire
    path(
        "histoire/<int:id>/",
        views.detail_histoire,
        name="detail_histoire"
    ),


    # Ajouter un chapitre
    path(
        "histoire/<int:id>/chapitre/",
        views.ajouter_chapitre,
        name="ajouter_chapitre"
    ),


    # Ajouter un commentaire
    path(
        "histoire/<int:id>/commentaire/",
        views.ajouter_commentaire,
        name="ajouter_commentaire"
    ),


    # Like
    path(
        "histoire/<int:id>/like/",
        views.aimer_histoire,
        name="aimer_histoire"
    ),


    # Sauvegarde
    path(
        "histoire/<int:id>/sauvegarder/",
        views.sauvegarder_histoire,
        name="sauvegarder_histoire"
    ),


    # Histoires sauvegardées
    path(
        "sauvegardes/",
        views.mes_sauvegardes,
        name="mes_sauvegardes"
    ),
]