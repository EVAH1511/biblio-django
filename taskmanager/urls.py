from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    
    # Inclusion globale de l'application accounts (sans namespace pour correspondre au template)
    path("accounts/", include("accounts.urls")),
    
    # Inclusion de l'application histoires (avec son namespace histoires:)
    path("histoires/", include("histoires.urls")),
    
    # Redirection automatique de la racine du site vers les histoires
    path("", RedirectView.as_view(url="histoires/", permanent=True)),
]
