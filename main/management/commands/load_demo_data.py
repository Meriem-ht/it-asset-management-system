from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from main.models import (
    EquipementType, Marque, Model, Ram, Processeur, System,
    Structure, Service, Utilisateur, Equipement, EquipementAssignment
)
from datetime import date, timedelta
import random


class Command(BaseCommand):
    help = 'Load demo data for the parc informatique application'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading demo data...')

        # Create demo users
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write('Created admin user: admin/admin123')

        if not User.objects.filter(username='user').exists():
            user = User.objects.create_user('user', 'user@example.com', 'user123')
            self.stdout.write('Created demo user: user/user123')

        # Create equipment types
        types_data = ['Ordinateur Portable', 'Ordinateur Desktop', 'Imprimante', 'Scanner', 'Tablette']
        for type_name in types_data:
            EquipementType.objects.get_or_create(nom=type_name)

        # Create brands
        brands_data = ['Dell', 'HP', 'Lenovo', 'Apple', 'Asus', 'Canon', 'Epson']
        for brand_name in brands_data:
            Marque.objects.get_or_create(nom=brand_name)

        # Create models
        models_data = ['Latitude 5420', 'ProBook 450', 'ThinkPad X1', 'MacBook Pro', 'Vivobook']
        for model_name in models_data:
            Model.objects.get_or_create(nom=model_name)

        # Create RAM options
        ram_data = ['4GB', '8GB', '16GB', '32GB']
        for ram_name in ram_data:
            Ram.objects.get_or_create(nom=ram_name)

        # Create processors
        processor_data = ['Intel i5-1135G7', 'Intel i7-1165G7', 'AMD Ryzen 5 5600U', 'Apple M1', 'AMD Ryzen 7 5800U']
        for proc_name in processor_data:
            Processeur.objects.get_or_create(nom=proc_name)

        # Create operating systems
        system_data = ['Windows 10 Pro', 'Windows 11 Pro', 'Ubuntu 20.04', 'macOS Monterey', 'Windows 10 Home']
        for sys_name in system_data:
            System.objects.get_or_create(nom=sys_name)

        # Create structures and services
        structure, _ = Structure.objects.get_or_create(nom='Direction Générale')
        services_data = ['Ressources Humaines', 'Finance', 'Informatique', 'Marketing']
        for service_name in services_data:
            Service.objects.get_or_create(nom=service_name, structure=structure)

        structure2, _ = Structure.objects.get_or_create(nom='Direction Technique')
        services_data2 = ['Développement', 'Maintenance', 'Qualité']
        for service_name in services_data2:
            Service.objects.get_or_create(nom=service_name, structure=structure2)

        # Create demo users with Arabic names
        first_names = ['Mohamed', 'Ahmed', 'Fatima', 'Amina', 'Karim', 'Sarah', 'Omar', 'Layla']
        last_names = ['Benali', 'Mokrani', 'Boudiaf', 'Boumediene', 'Abane', 'Ben M\'hidi', 'Kaddour', 'Zighout']
        
        services = list(Service.objects.all())
        
        for i in range(8):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            service = random.choice(services)
            
            utilisateur, created = Utilisateur.objects.get_or_create(
                email=f'{first_name.lower()}.{last_name.lower()}@example.com',
                defaults={
                    'nom': last_name,
                    'prénom': first_name,
                    'num_tlph': f'+213{random.randint(500000000, 799999999)}',
                    'service': service,
                    'structure': service.structure
                }
            )
            if created:
                self.stdout.write(f'Created user: {utilisateur}')

        # Create demo equipment
        equipement_types = list(EquipementType.objects.all())
        marques = list(Marque.objects.all())
        models = list(Model.objects.all())
        rams = list(Ram.objects.all())
        processors = list(Processeur.objects.all())
        systems = list(System.objects.all())
        
        etats = ['En Marche', 'En Panne', 'En Réparation', 'Stock', 'A Reformer']
        
        for i in range(20):
            equip_type = random.choice(equipement_types)
            marque = random.choice(marques)
            model = random.choice(models)
            ram = random.choice(rams)
            processor = random.choice(processors)
            system = random.choice(systems)
            etat = random.choice(etats)
            
            equipement, created = Equipement.objects.get_or_create(
                numserie=f'SN-{random.randint(100000, 999999)}',
                defaults={
                    'codebar': f'CB-{random.randint(100000, 999999)}',
                    'type': equip_type,
                    'marque': marque,
                    'model': model,
                    'etat': etat,
                    'date_arrivé': date.today() - timedelta(days=random.randint(30, 365)),
                    'ram': ram,
                    'processor': processor,
                    'system_exploitation': system
                }
            )
            if created:
                self.stdout.write(f'Created equipment: {equipement.numserie}')

        # Create some equipment assignments
        utilisateurs = list(Utilisateur.objects.all())
        equipments = list(Equipement.objects.filter(etat='En Marche'))
        
        # Shuffle equipment to ensure random assignment
        random.shuffle(equipments)
        
        # Assign each equipment to a unique user (one-to-one mapping)
        num_assignments = min(len(equipments), len(utilisateurs))
        for i in range(num_assignments):
            equip = equipments[i]
            user = utilisateurs[i]
            
            assignment, created = EquipementAssignment.objects.get_or_create(
                equipement=equip,
                affecter_a=user,
                defaults={
                    'date_affectation': date.today() - timedelta(days=random.randint(1, 90)),
                    'service_concerne': user.service,
                    'structure_concerne': user.structure,
                    'est_affecte': True
                }
            )
            if created:
                self.stdout.write(f'Created assignment: {equip.numserie} -> {user}')

        self.stdout.write(self.style.SUCCESS('Demo data loaded successfully!'))
