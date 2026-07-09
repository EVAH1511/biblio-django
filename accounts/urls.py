from django.urls import path

from . import views


urlpatterns = [

    path(
        "inscription/",
        views.inscription,
        name="inscription"
    ),


    path(
        "connexion/",
        views.connexion,
        name="login"
    ),


    path(
        "deconnexion/",
        views.deconnexion,
        name="logout"
    ),

]