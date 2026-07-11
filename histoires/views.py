from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Histoire, Chapitre, Commentaire, Like, HistoireSauvegardee
from .forms import HistoireForm, ChapitreForm, CommentaireForm

def liste_histoires(request):
    histoires = Histoire.objects.all().order_by("-id")
    context = {
        "histoires": histoires
    }
    # CORRIGÉ : Assure l'utilisation du sous-dossier au pluriel
    return render(request, "histoires/liste_histoires.html", context)

@login_required
def creer_histoire(request):
    if request.method == "POST":
        form = HistoireForm(request.POST)
        if form.is_valid():
            histoire = form.save(commit=False)
            histoire.auteur = request.user
            histoire.save()
            return redirect("histoires:liste_histoires")
    else:
        form = HistoireForm()
    # CORRIGÉ : Assure l'utilisation du sous-dossier au pluriel
    return render(request, "histoires/creer_histoire.html", {"form": form})

def detail_histoire(request, id):
    histoire = get_object_or_404(Histoire, id=id)
    chapitres = Chapitre.objects.filter(histoire=histoire)
    commentaires = Commentaire.objects.filter(histoire=histoire)
    # CORRIGÉ : Pointe précisément vers le dossier au pluriel avec s
    return render(
        request,
        "histoires/detail_histoire.html",
        {
            "histoire": histoire,
            "chapitres": chapitres,
            "commentaires": commentaires
        }
    )

@login_required
def ajouter_chapitre(request, id):
    histoire = get_object_or_404(Histoire, id=id)
    if request.method == "POST":
        form = ChapitreForm(request.POST)
        if form.is_valid():
            chapitre = form.save(commit=False)
            chapitre.histoire = histoire
            chapitre.save()
            return redirect("histoires:detail_histoire", id=id)
    else:
        form = ChapitreForm()
    # CORRIGÉ : Assure l'utilisation du sous-dossier au pluriel
    return render(request, "histoires/ajouter_chapitre.html", {"form": form, "histoire": histoire})

@login_required
def ajouter_commentaire(request, id):
    histoire = get_object_or_404(Histoire, id=id)
    if request.method == "POST":
        form = CommentaireForm(request.POST)
        if form.is_valid():
            commentaire = form.save(commit=False)
            commentaire.auteur = request.user
            commentaire.histoire = histoire
            commentaire.save()
    return redirect("histoires:detail_histoire", id=id)

@login_required
def aimer_histoire(request, id):
    histoire = get_object_or_404(Histoire, id=id)
    like, created = Like.objects.get_or_create(utilisateur=request.user, histoire=histoire)
    if not created:
        like.delete()
    return redirect("histoires:detail_histoire", id=id)

@login_required
def sauvegarder_histoire(request, id):
    histoire = get_object_or_404(Histoire, id=id)
    HistoireSauvegardee.objects.get_or_create(utilisateur=request.user, histoire=histoire)
    return redirect("histoires:liste_histoires")

@login_required
def mes_sauvegardes(request):
    sauvegardes = HistoireSauvegardee.objects.filter(utilisateur=request.user)
    # CORRIGÉ : Assure l'utilisation du sous-dossier au pluriel
    return render(request, "histoires/sauvegardes.html", {"sauvegardes": sauvegardes})
