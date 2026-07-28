from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import (
    EquipementType,
    Model,
    Marque,
    Utilisateur,
    Equipement,
    Ram,
    Processeur,
    System,
    Structure,
    Service,
    EquipementAssignment,
    EquipementRepair,
)


class CreateNewUser(UserCreationForm):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "username",
            "password1",
            "password2",
            "email",
        ]


class EquipementTypeForm(forms.ModelForm):
    class Meta:
        model = EquipementType
        fields = ["nom"]


class MarqueForm(forms.ModelForm):
    class Meta:
        model = Marque
        fields = ["nom"]


class ModelForm(forms.ModelForm):
    class Meta:
        model = Model
        fields = ["nom"]


class RamForm(forms.ModelForm):
    class Meta:
        model = Ram
        fields = ["nom"]


class ProcesseurForm(forms.ModelForm):
    class Meta:
        model = Processeur
        fields = ["nom"]


class SystemForm(forms.ModelForm):
    class Meta:
        model = System
        fields = ["nom"]


class UtilisateurForm(forms.ModelForm):
    class Meta:
        model = Utilisateur
        fields = ["nom", "prénom", "num_tlph", "email", "service", "structure"]


class StructureForm(forms.ModelForm):
    class Meta:
        model = Structure
        fields = ["nom"]


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ["nom"]


class EquipementForm(forms.ModelForm):
    class Meta:
        model = Equipement
        fields = [
            "type",
            "ram",
            "processor",
            "system_exploitation",
            "codebar",
            "numserie",
            "marque",
            "model",
            "date_arrivé",
        ]

    def clean(self):
        cleaned_data = super().clean()
        equipement_type = cleaned_data.get("type")

        # Check if the type is "pc" and validate the required fields
        if equipement_type and equipement_type.nom == "Pc":
            if not cleaned_data.get("ram"):
                self.add_error("ram", "RAM is required for PC type.")
            if not cleaned_data.get("processor"):
                self.add_error("processor", "Processor is required for PC type.")
            if not cleaned_data.get("system_exploitation"):
                self.add_error(
                    "system_exploitation",
                    "System Exploitation is required for PC type.",
                )


class EquipementAssignmentForm(forms.ModelForm):
    structure = forms.CharField(widget=forms.HiddenInput(), required=False)
    service = forms.CharField(widget=forms.HiddenInput(), required=False)
    numserie = forms.CharField(max_length=100)

    class Meta:
        model = EquipementAssignment
        fields = [
            "affecter_a",
            "date_affectation",
            "service_concerne",
            "structure_concerne",
        ]


class EquipmentFilterForm(forms.Form):
    etat = forms.ChoiceField(
        choices=Equipement.etat_choices,
        required=True,
        widget=forms.RadioSelect,
    )
    type = forms.ModelChoiceField(
        queryset=EquipementType.objects.all(),
        empty_label="Sélectionnez un type",
        required=False,
    )
    structure = forms.ModelChoiceField(
        queryset=Structure.objects.all(),
        empty_label="Sélectionnez une structure",
        required=False,
    )
    service = forms.ModelChoiceField(
        queryset=Service.objects.all(),
        empty_label="Sélectionnez un service",
        required=False,
    )
    marque = forms.ModelChoiceField(
        queryset=Marque.objects.all(),
        empty_label="Sélectionnez une marque",
        required=False,
    )

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)

    #     # self.fields["ram"].required = False
    #     # self.fields["processor"].required = False
    #     # self.fields["system_exploitation"].required = False
    #     # self.fields["etat"].required = False
    #     # self.fields["utilisateur"].required = False
    #     # self.fields["date_affectation"].required = False
    #     # self.fields["date_réparation"].required = False

    #     # Masquez initialement les champs spécifiques au PC
    #     self.fields["ram"].widget = forms.HiddenInput()
    #     self.fields["processor"].widget = forms.HiddenInput()
    #     self.fields["system_exploitation"].widget = forms.HiddenInput()

    #     # Rendre les champs visibles en fonction du type sélectionné
    #     if "type" in self.data:
    #         type_equipement = self.data.get("type")
    #         self.handle_type_change(type_equipement)

    # def handle_type_change(self, type_equipement):
    #     # Si le type est "pc", affichez les champs spécifiques
    #     if type_equipement == "Pc":
    #         self.fields["ram"].widget = forms.TextInput()
    #         self.fields["processor"].widget = forms.TextInput()
    #         self.fields["system_exploitation"].widget = forms.TextInput()
    #     else:
    #         # Cachez les champs spécifiques pour d'autres types
    #         self.fields["ram"].widget = forms.HiddenInput()
    #         self.fields["processor"].widget = forms.HiddenInput()
    #         self.fields["system_exploitation"].widget = forms.HiddenInput()


class EquipementEditForm(forms.ModelForm):
    class Meta:
        model = Equipement
        fields = ["etat", "ram", "processor", "system_exploitation"]

    date_reparation = forms.DateField(
        label="Date de Réparation",
        required=False,  # Make it optional
        widget=forms.HiddenInput(),
    )

    def clean(self):
        cleaned_data = super().clean()
        etat = cleaned_data.get("etat")

        # Validate that the date_reparation field is required when state is "En Réparation"
        if etat == "En Réparation" and not cleaned_data.get("date_reparation"):
            self.add_error(
                "date_reparation",
                "Date de Réparation is required for 'En Réparation' state.",
            )
