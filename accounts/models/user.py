from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrateur"
        DEMANDEUR = "DEMANDEUR", "Demandeur"
        PILOTE = "PILOTE", "Pilote"
        VALIDEUR = "VALIDEUR", "Valideur"
        EXECUTANT = "EXECUTANT", "Executant"

    role = models.CharField(
        max_length=20, choices=Role.choices, default=Role.DEMANDEUR)
    email = models.EmailField(unique=True)
    departement = models.CharField(max_length=20)

    

    def is_pilote(self):
        return self.role = self.Role.PILOTE

    def is_valideur (self) :
        return self.role = self.Role.VALIDEUR

    def is_executant(self) :
        return sel.role = self.Role.EXECUTANT        