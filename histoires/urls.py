from django.urls import path
from . import views

app_name = "histoires"


urlpatterns = [

    # ==========================
    # ACCUEIL : Liste des histoires
    # ==========================
    path(
        "",
        views.liste_histoires,
        name="liste_histoires"
    ),


    # ==========================
    # CREER UNE HISTOIRE
    # ==========================
    path(
        "creer/",
        views.creer_histoire,
        name="creer_histoire"
    ),


    # ==========================
    # DETAIL D'UNE HISTOIRE
    # ==========================
    path(
        "histoire/<int:id>/",
        views.detail_histoire,
        name="detail_histoire"
    ),


    # ==========================
    # AJOUTER UN CHAPITRE
    # ==========================
    path(
        "histoire/<int:id>/chapitre/",
        views.ajouter_chapitre,
        name="ajouter_chapitre"
    ),


    # ==========================
    # AJOUTER UN COMMENTAIRE
    # ==========================
    path(
        "histoire/<int:id>/commentaire/",
        views.ajouter_commentaire,
        name="ajouter_commentaire"
    ),


    # ==========================
    # AIMER UNE HISTOIRE
    # ==========================
    path(
        "histoire/<int:id>/like/",
        views.aimer_histoire,
        name="aimer_histoire"
    ),


    # ==========================
    # SAUVEGARDER UNE HISTOIRE
    # ==========================
    path(
        "histoire/<int:id>/sauvegarder/",
        views.sauvegarder_histoire,
        name="sauvegarder_histoire"
    ),


    # ==========================
    # MES HISTOIRES SAUVEGARDEES
    # ==========================
    path(
        "sauvegardes/",
        views.mes_sauvegardes,
        name="mes_sauvegardes"
    ),

]