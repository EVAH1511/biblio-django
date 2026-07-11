from django.db import models
from django.contrib.auth.models import User



# Modèle principal : Histoire

class Histoire(models.Model):

    auteur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="histoires"
    )

    titre = models.CharField(
        max_length=200
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to="histoires/",
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    date_modification = models.DateTimeField(
        auto_now=True
    )


    class Meta:
        ordering = ["-date_creation"]


    def _str_(self):

        return self.titre





# Modèle chapitre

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


    numero = models.PositiveIntegerField(
        default=1
    )


    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:

        ordering = ["numero"]


    def _str_(self):

        return f"{self.histoire.titre} - Chapitre {self.numero}"





# Commentaires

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


    class Meta:

        ordering = ["-date_creation"]


    def _str_(self):

        return f"{self.auteur.username} - {self.histoire.titre}"





# Likes

class Like(models.Model):

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )


    histoire = models.ForeignKey(
        Histoire,
        on_delete=models.CASCADE,
        related_name="likes"
    )


    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:

        unique_together = (
            "utilisateur",
            "histoire"
        )


    def _str_(self):

        return f"{self.utilisateur.username} aime {self.histoire.titre}"





# Histoires sauvegardées

class HistoireSauvegardee(models.Model):

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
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

        return f"{self.utilisateur.username} sauvegarde {self.histoire.titre}"