from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



class InscriptionForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Adresse email"
            }
        )
    )


    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Nom d'utilisateur"
            }
        )
    )


    password1 = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Mot de passe"
            }
        )
    )


    password2 = forms.CharField(
        label="Confirmer le mot de passe",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Confirmer le mot de passe"
            }
        )
    )



    class Meta:

        model = User

        fields = [
            "username",
            "email",
            "password1",
            "password2"
        ]