from django.urls import path
from . import views


urlpatterns = [

    # Accueil : liste des histoires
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


    # Histoires de l'utilisateur connecté
    path(
        "mes-histoires/",
        views.mes_histoires,
        name="mes_histoires"
    ),


    # Détail d'une histoire
    path(
        "<int:histoire_id>/",
        views.detail_histoire,
        name="detail_histoire"
    ),


    # Ajouter un chapitre
    path(
        "<int:histoire_id>/chapitre/ajouter/",
        views.ajouter_chapitre,
        name="ajouter_chapitre"
    ),





    # Like / retirer un like
    path(
        "<int:histoire_id>/like/",
        views.aimer_histoire,
        name="aimer_histoire"
    ),


    # Sauvegarder / retirer une sauvegarde
    path(
        "<int:histoire_id>/sauvegarder/",
        views.sauvegarder_histoire,
        name="sauvegarder_histoire"
    ),

]