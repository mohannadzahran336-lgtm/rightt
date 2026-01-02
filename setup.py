#!/usr/bin/env python
"""
Setup script for Right Tec Django Application
Run this after installing dependencies to set up the database and create initial data
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command
from core.models import CompanyInfo, Feature
from products.models import ProductCategory

def setup_database():
    """Run migrations and create initial data"""
    print("=" * 60)
    print("Right Tec Django Application Setup")
    print("=" * 60)
    
    # Run migrations
    print("\n1. Running migrations...")
    call_command('migrate')
    print("✓ Migrations completed")
    
    # Create default company info
    print("\n2. Creating company information...")
    company, created = CompanyInfo.objects.get_or_create(
        pk=1,
        defaults={
            'name': 'Right Tec',
            'location': 'SANA\'A, mdiriat althawra, sharie alqiada',
            'license_number': '16/2010',
            'ceo_name': 'BME. Esmail Almahdi',
            'phone': '00967 770 770 470',
            'whatsapp': '00967 775 012 345',
            'email': 'info@right-tec-medical.com',
            'email_secondary': 'eng.almahdi@gmail.com',
            'website': 'www.right-tec-medical.com',
            'mission': 'To provide high-quality medical products and services that meet international standards and support healthcare providers in delivering excellent patient care.',
            'vision': 'To be the leading medical solutions provider in Yemen and the region, known for innovation, reliability, and customer satisfaction.',
        }
    )
    if created:
        print("✓ Company information created")
    else:
        print("✓ Company information already exists")
    
    # Create default features
    print("\n3. Creating default features...")
    features_data = [
        {
            'title': 'Quality Assured',
            'description': 'International standards and rigorous quality control',
            'icon': 'fas fa-check-circle',
            'order': 1
        },
        {
            'title': 'Global Partners',
            'description': 'Cooperation with leading companies worldwide',
            'icon': 'fas fa-globe',
            'order': 2
        },
        {
            'title': 'Fast Delivery',
            'description': 'Efficient logistics and timely delivery',
            'icon': 'fas fa-truck',
            'order': 3
        },
        {
            'title': 'Expert Support',
            'description': 'Professional team ready to assist you',
            'icon': 'fas fa-headset',
            'order': 4
        },
    ]
    
    for feature_data in features_data:
        feature, created = Feature.objects.get_or_create(
            title=feature_data['title'],
            defaults=feature_data
        )
        if created:
            print(f"  ✓ Created feature: {feature_data['title']}")
    
    # Create default product categories
    print("\n4. Creating default product categories...")
    categories_data = [
        {
            'name': 'Medical Supplies',
            'slug': 'medical-supplies',
            'description': 'High-quality medical supplies and consumables for healthcare providers',
            'category_type': 'medical_supplies',
            'order': 1
        },
        {
            'name': 'Dental Solutions',
            'slug': 'dental-solutions',
            'description': 'Superior dental products and technology for dental professionals',
            'category_type': 'dental_solutions',
            'order': 2
        },
        {
            'name': 'In-Vitro Diagnostic Solutions',
            'slug': 'ivd-solutions',
            'description': 'Advanced laboratory diagnostic solutions for accurate testing',
            'category_type': 'ivd_solutions',
            'order': 3
        },
        {
            'name': 'Medical Equipment',
            'slug': 'medical-equipment',
            'description': 'Innovative medical equipment and systems for healthcare facilities',
            'category_type': 'medical_equipment',
            'order': 4
        },
    ]
    
    for category_data in categories_data:
        category, created = ProductCategory.objects.get_or_create(
            slug=category_data['slug'],
            defaults=category_data
        )
        if created:
            print(f"  ✓ Created category: {category_data['name']}")
    
    print("\n" + "=" * 60)
    print("Setup completed successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Create a superuser account:")
    print("   python manage.py createsuperuser")
    print("\n2. Run the development server:")
    print("   python manage.py runserver")
    print("\n3. Access the application:")
    print("   - Website: http://127.0.0.1:8000/")
    print("   - Admin Dashboard: http://127.0.0.1:8000/dashboard/login/")
    print("   - Django Admin: http://127.0.0.1:8000/admin/")
    print("\n" + "=" * 60)

if __name__ == '__main__':
    setup_database()
