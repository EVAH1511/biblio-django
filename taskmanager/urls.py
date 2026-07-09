from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [

    # Administration Django
    path(
        "admin/",
        admin.site.urls
    ),


    # Application histoires
    path(
        "",
        include("histoires.urls")
    ),


    # Gestion des comptes utilisateurs
    path(
        "accounts/",
        include("accounts.urls")
    ),

]


# Gestion des fichiers médias en développement
if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )