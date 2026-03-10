import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from vault.models import Project
from django.contrib.auth.models import User

def seed_data():
    print("Starting data seed...")
    
    # Ensuring a superuser exists
    admin, created = User.objects.get_or_create(username='admin')
    if created:
        admin.set_password('nnpc2026')
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()
        print("- Superuser 'admin' created (Pass: nnpc2026)")

    projects = [
        {"name": "Benin Depot Tank 01 Maintenance", "loc": "Benin City"},
        {"name": "Flow Station Gas Compressor Overhaul", "loc": "Ologbo"},
        {"name": "Pipeline Integrity Test - Section B", "loc": "Ugbenu"},
        {"name": "Refinery Cooling Tower Calibration", "loc": "Benin City"},
        {"name": "Fire Water System Upgrade", "loc": "Benin Depot"},
    ]

    for p_data in projects:
        project, created = Project.objects.get_or_create(
            name=p_data['name'],
            defaults={
                'location': p_data['loc'],
                'lead_engineer': admin,
                'status': 'DESIGN'
            }
        )
        if created:
            print(f"- Created Project: {project.ref_number}")

    print("Seed complete! Run 'python manage.py runserver' and check the dashboard.")

if __name__ == '__main__':
    seed_data()