from django.db import models


class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)
    categorie = models.CharField(max_length=100)
    description = models.TextField()
    annee_publication = models.IntegerField()
    fichier_pdf = models.FileField(upload_to='livres_pdfs/', blank=True, null=True)
    date_ajout = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.titre