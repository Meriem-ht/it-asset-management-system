from django.db import models
from django.core.exceptions import ValidationError
from django.db.models.signals import pre_save
from django.dispatch import receiver


# Modèle pour les types d'équipements
class EquipementType(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom


# Modèle pour les marques
class Marque(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom


# Modèle pour les modèles
class Model(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom


# Modèle pour ram
class Ram(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom


# Modèle pour Processeur
class Processeur(models.Model):
    nom = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.nom


# Modèle pour Systéme
class System(models.Model):
    nom = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.nom


# Model for Structure
class Structure(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


# Model for Service
class Service(models.Model):
    nom = models.CharField(max_length=100)
    structure = models.ForeignKey(Structure, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.nom


# Modèle pour les utilisateurs
class Utilisateur(models.Model):
    nom = models.CharField(max_length=100)
    prénom = models.CharField(max_length=100)
    num_tlph = models.CharField(max_length=20, blank=True)
    email = models.EmailField(unique=True, blank=True)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    structure = models.ForeignKey(Structure, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"{self.nom} {self.prénom}"


# Modèle pour les équipements
class Equipement(models.Model):
    codebar = models.CharField(max_length=100, unique=True, null=True, blank=True)
    numserie = models.CharField(max_length=100, unique=True, null=True)
    type = models.ForeignKey(EquipementType, on_delete=models.CASCADE, null=True)
    marque = models.ForeignKey(Marque, on_delete=models.CASCADE, null=True)
    model = models.ForeignKey(Model, on_delete=models.CASCADE, null=True)
    etat_choices = [
        ("En Marche", "En Marche"),
        ("En Panne", "En Panne"),
        ("En Réparation", "En Réparation"),
        ("Pre- A Reformer", "Pre- A Reformer"),
        ("A Reformer", "A Reformer"),
        ("Reformer", "Reformer"),
        ("Stock", "Stock"),
    ]
    etat = models.CharField(max_length=100, choices=etat_choices, default="Stock")
    date_arrivé = models.DateField(null=True)
    ram = models.ForeignKey(Ram, on_delete=models.CASCADE, null=True, blank=True)
    processor = models.ForeignKey(
        Processeur, on_delete=models.CASCADE, null=True, blank=True
    )
    system_exploitation = models.ForeignKey(
        System, on_delete=models.CASCADE, null=True, blank=True
    )

    def latest_assignment(self):
        try:
            return self.equipementassignment_set.latest("date_affectation")
        except EquipementAssignment.DoesNotExist:
            return None

    def __str__(self):
        return self.numserie


class EquipementRepair(models.Model):
    equipement = models.ForeignKey(Equipement, on_delete=models.CASCADE)
    date_reparation = models.DateField()

    def __str__(self):
        return f"Repairation de {self.equipement} on {self.date_reparation}"


class EquipementAssignment(models.Model):
    equipement = models.ForeignKey(Equipement, on_delete=models.CASCADE, null=True)
    affecter_a = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, null=True)
    date_affectation = models.DateField(null=True)
    service_concerne = models.ForeignKey(
        Service, on_delete=models.SET_NULL, null=True, blank=True
    )
    structure_concerne = models.ForeignKey(
        Structure, on_delete=models.SET_NULL, null=True, blank=True
    )
    est_affecte = models.BooleanField(default=True)

    def __str__(self):
        equipement_str = str(self.equipement) if self.equipement else "N/A"
        affecter_a_str = str(self.affecter_a) if self.affecter_a else "N/A"
        date_affectation_str = (
            self.date_affectation.strftime("%b. %d, %Y")
            if self.date_affectation
            else "N/A"
        )

        return f"Equipement: {equipement_str}, Assigned to: {affecter_a_str}, Date: {date_affectation_str}"


from django.core.exceptions import ValidationError


@receiver(pre_save, sender=EquipementAssignment)
def check_assignment_rules(sender, instance, **kwargs):
    # Check if the equipment is already assigned to someone else
    existing_assignment = (
        EquipementAssignment.objects.filter(
            equipement=instance.equipement, est_affecte=True
        )
        .exclude(pk=instance.pk)
        .first()
    )

    if existing_assignment:
        raise ValidationError("Cet Equipement est déjà affecté à un autre utilisateur.")
