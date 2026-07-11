from django.urls import path
from . import views

# ATTENTION : Pas de app_name = "accounts" ici pour correspondre à votre base.html
urlpatterns = [
    path("inscription/", views.inscription, name="inscription"),
    path("connexion/", views.connexion, name="login"),
    path("deconnexion/", views.deconnexion, name="deconnexion"),
]
