from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from django.contrib.auth import (
    authenticate,
    login as auth_login,
    logout
)

from django.contrib import messages



# =========================
# INSCRIPTION
# =========================

def inscription(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password_confirmation = request.POST.get(
            "password_confirmation"
        )


        if password != password_confirmation:

            messages.error(
                request,
                "Les mots de passe ne correspondent pas."
            )

            return redirect("inscription")



        if User.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                "Ce nom d'utilisateur existe déjà."
            )

            return redirect("inscription")



        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )


        user.save()


        messages.success(
            request,
            "Compte créé avec succès. Connectez-vous."
        )


        return redirect("login")



    return render(
        request,
        "accounts/inscription.html"
    )





# =========================
# CONNEXION
# =========================

def connexion(request):

    if request.method == "POST":

        username = request.POST.get(
            "username"
        )

        password = request.POST.get(
            "password"
        )


        utilisateur = authenticate(
            request,
            username=username,
            password=password
        )


        if utilisateur is not None:

            auth_login(
                request,
                utilisateur
            )


            return redirect(
                "liste_histoires"
            )



        else:

            messages.error(
                request,
                "Nom d'utilisateur ou mot de passe incorrect."
            )



    return render(
        request,
        "accounts/connexion.html"
    )





# =========================
# DECONNEXION
# =========================

def deconnexion(request):

    logout(request)


    return redirect(
        "login"
    )