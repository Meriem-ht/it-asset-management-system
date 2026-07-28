from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.userLogin, name="login"),
    path("logout/", views.userLogout, name="logout"),
    path("register/", views.register, name="register"),
    path(
        "ajouter-type/",
        views.ajouterType,
        name="ajouter-type",
    ),
    path(
        "ajouter-utilisateur/",
        views.ajouterUtilisateur,
        name="ajouter-utilisateur",
    ),
    path(
        "ajouter-equipement/",
        views.ajouterEquipement,
        name="ajouter-equipement",
    ),
    path(
        "ajouter-marque/",
        views.ajouterMarque,
        name="ajouter-marque",
    ),
    path(
        "ajouter-model/",
        views.ajouterModel,
        name="ajouter-model",
    ),
    path(
        "ajouter-ram/",
        views.ajouterRam,
        name="ajouter-ram",
    ),
    path(
        "ajouter-proce/",
        views.ajouterProcesseur,
        name="ajouter-processeur",
    ),
    path(
        "ajouter-system/",
        views.ajouterSystem,
        name="ajouter-system",
    ),
    path(
        "affecter-equipement/",
        views.affecterEquipement,
        name="affecter-equipement",
    ),
    path(
        "list-equipement/",
        views.listeEquipement,
        name="list-equipement",
    ),
    path(
        "generate-bill/<int:assignment_id>/", views.generate_bill, name="generate-bill"
    ),
    path("get-user-data/<int:user_id>/", views.get_user_data, name="get_user_data"),
    path("ajouter-structure/", views.ajouterStructure, name="ajouter-structure"),
    path("get_services/<int:structure_id>/", views.get_services, name="get_services"),
    path(
        "modifier-equipement/<int:pk>/",
        views.modifierEquipement,
        name="modifier-equipement",
    ),
]
