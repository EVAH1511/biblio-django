from django import forms

from .models import (
    Histoire,
    Chapitre,
    Commentaire
)



class HistoireForm(forms.ModelForm):

    class Meta:

        model = Histoire

        fields = [
            "titre",
            "description",
        ]

        widgets = {

            "titre": forms.TextInput(
                attrs={
                    "placeholder": "Titre de l'histoire",
                    "class": "form-control"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "placeholder": "Décrivez votre histoire...",
                    "rows": 6,
                    "class": "form-control"
                }
            ),

        }





class ChapitreForm(forms.ModelForm):

    class Meta:

        model = Chapitre

        fields = [
            "titre",
            "contenu",
        ]


        widgets = {

            "titre": forms.TextInput(
                attrs={
                    "placeholder": "Titre du chapitre",
                    "class": "form-control"
                }
            ),

            "contenu": forms.Textarea(
                attrs={
                    "placeholder": "Écrivez le contenu du chapitre...",
                    "rows": 10,
                    "class": "form-control"
                }
            ),

        }





class CommentaireForm(forms.ModelForm):

    class Meta:

        model = Commentaire

        fields = [
            "contenu",
        ]


        widgets = {

            "contenu": forms.Textarea(
                attrs={
                    "placeholder": "Écrire un commentaire...",
                    "rows": 4,
                    "class": "form-control"
                }
            ),

        }