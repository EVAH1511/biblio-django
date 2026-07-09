from django.db import models
from django.contrib.auth.models import User


class Histoire(models.Model):

    titre = models.CharField(
        max_length=200
    )

    description = models.TextField()

    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="histoires"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def _str_(self):
        return self.titre



class Chapitre(models.Model):

    histoire = models.ForeignKey(
        Histoire,
        on_delete=models.CASCADE,
        related_name="chapitres"
    )

    titre = models.CharField(
        max_length=200
    )

    contenu = models.TextField()

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def _str_(self):
        return self.titre



class Commentaire(models.Model):

    histoire = models.ForeignKey(
        Histoire,
        on_delete=models.CASCADE,
        related_name="commentaires"
    )

    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    contenu = models.TextField()

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def _str_(self):
        return f"Commentaire de {self.auteur.username}"



class Like(models.Model):

    histoire = models.ForeignKey(
        Histoire,
        on_delete=models.CASCADE,
        related_name="likes"
    )

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:
        unique_together = (
            "histoire",
            "utilisateur"
        )


    def _str_(self):
        return f"{self.utilisateur.username} aime {self.histoire.titre}"



class HistoireSauvegardee(models.Model):

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="histoires_sauvegardees"
    )

    histoire = models.ForeignKey(
        Histoire,
        on_delete=models.CASCADE,
        related_name="sauvegardes"
    )

    date_sauvegarde = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:
        unique_together = (
            "utilisateur",
            "histoire"
        )


    def _str_(self):
        return f"{self.utilisateur.username} - {self.histoire.titre}"