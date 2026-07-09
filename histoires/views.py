from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required


from .models import (
    Histoire,
    Chapitre,
    Commentaire,
    Like,
    HistoireSauvegardee
)


from .forms import (
    HistoireForm,
    ChapitreForm,
    CommentaireForm
)



# Liste de toutes les histoires

def liste_histoires(request):

    histoires = Histoire.objects.all().order_by("-date_creation")

    return render(
        request,
        "histoire/liste_histoires.html",
        {
            "histoires": histoires
        }
    )





# Détail d'une histoire

def detail_histoire(request, histoire_id):
    
    histoire = get_object_or_404(
        Histoire,
        id=histoire_id
    )


    commentaire_form = CommentaireForm()


    if request.method == "POST":

        if request.user.is_authenticated:

            commentaire_form = CommentaireForm(
                request.POST
            )


            if commentaire_form.is_valid():

                commentaire = commentaire_form.save(
                    commit=False
                )

                commentaire.histoire = histoire

                commentaire.auteur = request.user

                commentaire.save()


                return redirect(
                    "detail_histoire",
                    histoire_id=histoire.id
                )


    return render(
        request,
        "histoire/detail_histoire.html",
        {
            "histoire": histoire,
            "commentaire_form": commentaire_form
        }
    )




# Créer une histoire

@login_required
def creer_histoire(request):

    if request.method == "POST":

        form = HistoireForm(request.POST)


        if form.is_valid():

            histoire = form.save(commit=False)

            histoire.auteur = request.user

            histoire.save()


            return redirect(
                "detail_histoire",
                histoire_id=histoire.id
            )


    else:

        form = HistoireForm()



    return render(
        request,
        "histoire/creer_histoire.html",
        {
            "form": form
        }
    )





# Mes histoires

@login_required
def mes_histoires(request):

    histoires = Histoire.objects.filter(
        auteur=request.user
    ).order_by("-date_creation")


    return render(
        request,
        "histoire/mes_histoires.html",
        {
            "histoires": histoires
        }
    )





# Ajouter un chapitre

@login_required
def ajouter_chapitre(request, histoire_id):

    histoire = get_object_or_404(
        Histoire,
        id=histoire_id
    )


    if request.method == "POST":

        form = ChapitreForm(request.POST)


        if form.is_valid():

            chapitre = form.save(commit=False)

            chapitre.histoire = histoire

            chapitre.save()


            return redirect(
                "detail_histoire",
                histoire_id=histoire.id
            )


    else:

        form = ChapitreForm()



    return render(
        request,
        "histoire/ajouter_chapitre.html",
        {
            "form": form,
            "histoire": histoire
        }
    )





# Ajouter un commentaire

@login_required
def ajouter_commentaire(request, histoire_id):

    histoire = get_object_or_404(
        Histoire,
        id=histoire_id
    )


    if request.method == "POST":

        form = CommentaireForm(request.POST)


        if form.is_valid():

            commentaire = form.save(commit=False)

            commentaire.histoire = histoire

            commentaire.auteur = request.user

            commentaire.save()


            return redirect(
                "detail_histoire",
                histoire_id=histoire.id
            )


    else:

        form = CommentaireForm()



    return render(
        request,
        "histoire/ajouter_commentaire.html",
        {
            "form": form,
            "histoire": histoire
        }
    )





# Like / retirer like

@login_required
def aimer_histoire(request, histoire_id):

    histoire = get_object_or_404(
        Histoire,
        id=histoire_id
    )


    like = Like.objects.filter(
        histoire=histoire,
        utilisateur=request.user
    )


    if like.exists():

        like.delete()

    else:

        Like.objects.create(
            histoire=histoire,
            utilisateur=request.user
        )


    return redirect(
        "detail_histoire",
        histoire_id=histoire.id
    )





# Sauvegarder / retirer sauvegarde

@login_required
def sauvegarder_histoire(request, histoire_id):

    histoire = get_object_or_404(
        Histoire,
        id=histoire_id
    )


    sauvegarde = HistoireSauvegardee.objects.filter(
        histoire=histoire,
        utilisateur=request.user
    )


    if sauvegarde.exists():

        sauvegarde.delete()

    else:

        HistoireSauvegardee.objects.create(
            histoire=histoire,
            utilisateur=request.user
        )


    return redirect(
        "detail_histoire",
        histoire_id=histoire.id
    )