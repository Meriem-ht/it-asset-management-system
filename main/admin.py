from django.contrib import admin
from .models import (
    EquipementType,
    Equipement,
    Utilisateur,
    Marque,
    Model,
    Service,
    Structure,
    Ram,
    Processeur,
    System,
    EquipementAssignment,
    EquipementRepair,
)

admin.site.register(Equipement)
admin.site.register(Utilisateur)
admin.site.register(EquipementRepair)
admin.site.register(Marque)
admin.site.register(Model)
admin.site.register(Service)
admin.site.register(Structure)
admin.site.register(EquipementType)
admin.site.register(Ram)
admin.site.register(Processeur)
admin.site.register(System)
admin.site.register(EquipementAssignment)
