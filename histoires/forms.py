from django import forms

from .models import (
    Histoire,
    Chapitre,
    Commentaire
)



# Formulaire de création d'une histoire

class HistoireForm(forms.ModelForm):

    class Meta:

        model = Histoire

        fields = [
            "titre",
            "description",
            "image",
        ]

        widgets = {

            "titre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Titre de l'histoire"
                }
            ),


            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Résumé de votre histoire",
                    "rows": 5
                }
            ),


            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

        }





# Formulaire pour ajouter un chapitre

class ChapitreForm(forms.ModelForm):

    class Meta:

        model = Chapitre

        fields = [
            "titre",
            "numero",
            "contenu",
        ]


        widgets = {

            "titre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Titre du chapitre"
                }
            ),


            "numero": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1
                }
            ),


            "contenu": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Écrire le contenu du chapitre",
                    "rows": 10
                }
            ),

        }





# Formulaire de commentaire

class CommentaireForm(forms.ModelForm):

    class Meta:

        model = Commentaire


        fields = [
            "contenu",
        ]


        widgets = {

            "contenu": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Écrire un commentaire...",
                    "rows": 4
                }
            ),

        }