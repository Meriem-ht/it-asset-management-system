# views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.forms import formset_factory
from django.db.models import Q
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .decorators import admin_required, notLoggedUsers
from .forms import (
    EquipementTypeForm,
    MarqueForm,
    ModelForm,
    UtilisateurForm,
    EquipementForm,
    RamForm,
    ProcesseurForm,
    SystemForm,
    ServiceForm,
    StructureForm,
    EquipementAssignmentForm,
    EquipmentFilterForm,
    EquipementEditForm,
    CreateNewUser,
)
from .models import (
    EquipementType,
    Model,
    Marque,
    Processeur,
    System,
    Ram,
    Structure,
    Service,
    Utilisateur,
    Equipement,
    EquipementAssignment,
    EquipementRepair,
)


@login_required(login_url="login")
def home(response):
    return render(response, "main/base.html", {})


@login_required(login_url="login")
@admin_required
def register(request):
    form = CreateNewUser()
    if request.method == "POST":
        form = CreateNewUser(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employé ajouté avec succès !")

    return render(request, "main/register.html", {"form": form})


@notLoggedUsers
def userLogin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("ajouter-equipement")
        else:
            messages.info(request, "Credentials error")

    return render(request, "main/login.html", {})


@login_required(login_url="login")
def userLogout(request):
    logout(request)
    return redirect("login")


@login_required(login_url="login")
def ajouterType(request):
    if request.method == "POST":
        form = EquipementTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("ajouter-equipement")

    else:
        form = EquipementTypeForm()

    return render(request, "main/ajoutertype.html", {"form": form})


@login_required(login_url="login")
def ajouterMarque(request):
    if request.method == "POST":
        form = MarqueForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("ajouter-equipement")
    else:
        form = MarqueForm()

    return render(request, "main/ajoutermarque.html", {"form": form})


@login_required(login_url="login")
def ajouterModel(request):
    if request.method == "POST":
        form = ModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("ajouter-equipement")
    else:
        form = ModelForm()
        redirect("ajouter-equipement")

    return render(request, "main/ajoutermodel.html", {"form": form})


@login_required(login_url="login")
def ajouterRam(request):
    if request.method == "POST":
        form = RamForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("ajouter-equipement")
    else:
        form = RamForm()

    return render(request, "main/ajouterram.html", {"form": form})


@login_required(login_url="login")
def ajouterProcesseur(request):
    if request.method == "POST":
        form = ProcesseurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("ajouter-equipement")
    else:
        form = ProcesseurForm()

    return render(request, "main/ajouterproce.html", {"form": form})


@login_required(login_url="login")
def ajouterSystem(request):
    if request.method == "POST":
        form = SystemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("ajouter-equipement")
    else:
        form = SystemForm()

    return render(request, "main/ajoutersys.html", {"form": form})


@login_required(login_url="login")
@admin_required
def ajouterStructure(request):
    ServiceFormSet = formset_factory(ServiceForm, extra=1, can_delete=True)

    if request.method == "POST":
        structure_form = StructureForm(request.POST)
        service_formset = ServiceFormSet(request.POST, prefix="service")

        if structure_form.is_valid() and service_formset.is_valid():
            nom_structure = structure_form.cleaned_data["nom"]
            structure, created = Structure.objects.get_or_create(nom=nom_structure)

            for service_form in service_formset:
                if service_form.cleaned_data.get("DELETE"):
                    continue
                nom_service = service_form.cleaned_data["nom"]
                Service.objects.create(nom=nom_service, structure=structure)
        messages.success(request, "Structure,service ajouté avec succès !")

    else:
        structure_form = StructureForm()
        service_formset = ServiceFormSet(prefix="service")

    return render(
        request,
        "main/ajouterstructure.html",
        {"structure_form": structure_form, "service_formset": service_formset},
    )


@login_required(login_url="login")
def ajouterUtilisateur(request):
    if request.method == "POST":
        form = UtilisateurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("affecter-equipement")

    else:
        form = UtilisateurForm()
    structures = Structure.objects.all()

    return render(
        request, "main/ajouterutili.html", {"form": form, "structures": structures}
    )


@login_required(login_url="login")
def ajouterEquipement(request):
    if request.method == "POST":
        form = EquipementForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Equipement ajouté avec succès !")
    else:
        form = EquipementForm()

    equipement_types = EquipementType.objects.all()
    marques = Marque.objects.all()
    models = Model.objects.all()
    ram = Ram.objects.all()
    processeur = Processeur.objects.all()
    system = System.objects.all()
    return render(
        request,
        "main/ajouterequip.html",
        {
            "form": form,
            "equipement_types": equipement_types,
            "marques": marques,
            "models": models,
            "rams": ram,
            "systems": system,
            "processeurs": processeur,
        },
    )


@login_required(login_url="login")
def get_services(request, structure_id):
    services = Service.objects.filter(structure_id=structure_id).values("id", "nom")
    return JsonResponse(list(services), safe=False)


@login_required(login_url="login")
def get_user_data(request, user_id):
    user = Utilisateur.objects.get(id=user_id)
    print(user)
    data = {
        "structure": user.structure.nom,
        "service": user.service.nom,
        "service_id": user.service_id,
        "structure_id": user.structure_id,
    }
    return JsonResponse(data)


@login_required(login_url="login")
def affecterEquipement(request):
    assignment_id = None
    if request.method == "POST":
        form = EquipementAssignmentForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data.get("affecter_a")
            date_affectation = form.cleaned_data.get("date_affectation")
            numserie = form.cleaned_data.get("numserie")
            service_concerne = form.cleaned_data.get("service_concerne")
            structure_concerne = form.cleaned_data.get("structure_concerne")
            equipement = Equipement.objects.get(numserie=numserie)
            assignment = EquipementAssignment.objects.create(
                equipement=equipement,
                affecter_a=user,
                date_affectation=date_affectation,
                service_concerne=service_concerne,
                structure_concerne=structure_concerne,
            )
            assignment_id = assignment.id
            equipement.etat = "En Marche"
            equipement.save()

            return JsonResponse(
                {
                    "message": "Equipement assigned successfully",
                    "assignment_id": assignment_id,
                }
            )
        else:
            return JsonResponse({"error": form.errors}, status=400)
    else:
        form = EquipementAssignmentForm()

    utilisateurs = Utilisateur.objects.all()
    return render(
        request,
        "main/affecterequi.html",
        {"form": form, "utilisateurs": utilisateurs, "assignment_id": assignment_id},
    )


@login_required(login_url="login")
def generate_bill(request, assignment_id):
    assignment = get_object_or_404(EquipementAssignment, pk=assignment_id)

    # Retrieve equipment and user information from the assignment
    equipment_info = {
        "type": assignment.equipement.type,
        "model": assignment.equipement.model,
        "marque": assignment.equipement.marque,
        "codebar": assignment.equipement.codebar,
        "numserie": assignment.equipement.numserie,
    }

    user_info = {
        "nom": assignment.affecter_a.nom,
        "prénom": assignment.affecter_a.prénom,
    }

    dateAffectation = assignment.date_affectation

    # Render the bill template with the equipment and user information
    context = {
        "equipment_info": equipment_info,
        "user_info": user_info,
        "dateaffe": dateAffectation,
    }
    return render(request, "main/decharge.html", context)


@login_required(login_url="login")
def listeEquipement(request):
    form = EquipmentFilterForm(request.GET)
    queryset = Equipement.objects.all()

    if form.is_valid():
        etat_filter = form.cleaned_data.get("etat")
        type_filter = form.cleaned_data.get("type")
        structure_filter = form.cleaned_data.get("structure")
        service_filter = form.cleaned_data.get("service")
        marque_filter = form.cleaned_data.get("marque")

        # Initialize a list to hold all filter conditions
        filters = []

        # Filter by 'etat' (required)
        if etat_filter:
            filters.append(Q(etat=etat_filter))

        # Filter by 'type'
        if type_filter:
            filters.append(Q(type__nom=type_filter))

        # Filter by 'structure'
        if structure_filter:
            filters.append(Q(equipementassignment__structure_concerne=structure_filter))

        # Filter by 'service'
        if service_filter:
            filters.append(Q(equipementassignment__service_concerne=service_filter))

        # Filter by 'marque'
        if marque_filter:
            filters.append(Q(marque__nom=marque_filter))

        # Combine all filter conditions using Q objects with OR logic
        if filters:
            combined_filter = Q()
            for condition in filters:
                combined_filter &= condition
            queryset = queryset.filter(combined_filter)
        queryset = queryset.prefetch_related("equipementassignment_set")

        print(queryset)
    else:
        print(form.errors)
    types = EquipementType.objects.all()
    marques = Marque.objects.all()
    structures = Structure.objects.all()
    services = Service.objects.all()
    context = {
        "equipments": queryset,
        "form": form,
        "types": types,
        "marques": marques,
        "structures": structures,
        "services": services,
    }

    return render(request, "main/listequipement.html", context)


@login_required(login_url="login")
def modifierEquipement(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    if request.method == "POST":
        equipement_form = EquipementEditForm(request.POST, instance=equipement)

        if equipement_form.is_valid():
            equipement = equipement_form.save(commit=False)

            if equipement.etat == "En Réparation":
                date_repair = request.POST.get("date_reparation")
                if date_repair:
                    EquipementRepair.objects.create(
                        equipement=equipement, date_reparation=date_repair
                    )
            equipement.save()

            if equipement.etat != "En Marche":
                equipement_assignment = (
                    EquipementAssignment.objects.filter(
                        equipement=equipement, est_affecte=True
                    )
                    .order_by("-date_affectation")
                    .first()
                )
                if equipement_assignment:
                    equipement_assignment.est_affecte = False
                    equipement_assignment.save()
    else:
        equipement_form = EquipementEditForm(instance=equipement)
    rams = Ram.objects.all()
    processors = Processeur.objects.all()
    systems = System.objects.all()

    return render(
        request,
        "main/modifierequipement.html",
        {
            "equipement": equipement,
            "equipement_form": equipement_form,
            "rams": rams,
            "systems": systems,
            "processors": processors,
        },
    )
