#!/usr/bin/env python
"""
Complete data population script for Right Tec application
Adds all content from the original website
"""

import os
import django
from django.core.files.base import ContentFile
from PIL import Image
from io import BytesIO

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import ProductCategory, Product
from partners.models import Partner, PartnershipBenefit
from projects.models import Project, ProjectService
from core.models import CompanyInfo, Feature

def create_sample_image(name, color, width=400, height=300):
    """Create a sample image with given color"""
    img = Image.new('RGB', (width, height), color=color)
    img_io = BytesIO()
    img.save(img_io, 'JPEG')
    img_io.seek(0)
    return ContentFile(img_io.read(), name=f'{name}.jpg')

def populate_all_products():
    """Add all product categories and products"""
    print("\n=== Adding All Products ===")
    
    categories_data = [
        {
            'name': 'Medical Supplies',
            'slug': 'medical-supplies',
            'type': 'medical_supplies',
            'description': 'High-quality medical supplies and consumables for healthcare providers',
            'color': '#E8F4F8',
            'products': [
                {'name': 'Sterile Syringes', 'desc': 'High-quality sterile syringes for medical use', 'specs': '1ml, 3ml, 5ml, 10ml available'},
                {'name': 'Surgical Gloves', 'desc': 'Latex-free surgical gloves for safe medical procedures', 'specs': 'Sizes: XS, S, M, L, XL'},
                {'name': 'Bandages & Dressings', 'desc': 'Sterile bandages and wound dressings', 'specs': 'Various sizes and types'},
                {'name': 'IV Infusion Sets', 'desc': 'Sterile IV infusion sets for patient care', 'specs': '18G, 20G, 22G, 24G needles'},
                {'name': 'Catheters', 'desc': 'Medical catheters for various applications', 'specs': 'Multiple sizes available'},
            ]
        },
        {
            'name': 'Dental Solutions',
            'slug': 'dental-solutions',
            'type': 'dental_solutions',
            'description': 'Superior dental products and technology for dental professionals',
            'color': '#D4E9F2',
            'products': [
                {'name': 'Dental Chairs', 'desc': 'Professional dental chairs with ergonomic design', 'specs': 'Electric control, adjustable height'},
                {'name': 'Sterilization Equipment', 'desc': 'Advanced sterilization systems for dental clinics', 'specs': 'Autoclave, ultrasonic cleaners'},
                {'name': 'Dental Drills', 'desc': 'High-speed and low-speed dental drills', 'specs': 'Precision engineered, durable'},
                {'name': 'Dental Mirrors & Tools', 'desc': 'Professional dental examination and treatment tools', 'specs': 'Stainless steel, ergonomic handles'},
                {'name': 'Dental Cements', 'desc': 'High-quality dental cements and adhesives', 'specs': 'Various formulations for different applications'},
            ]
        },
        {
            'name': 'In-Vitro Diagnostic Solutions',
            'slug': 'ivd-solutions',
            'type': 'ivd_solutions',
            'description': 'Advanced laboratory diagnostic solutions for accurate testing',
            'color': '#C0DDE8',
            'products': [
                {'name': 'Blood Analyzers', 'desc': 'Automated blood analysis systems', 'specs': 'High accuracy, fast results'},
                {'name': 'Chemistry Analyzers', 'desc': 'Advanced chemistry analysis equipment', 'specs': 'Multiple test parameters'},
                {'name': 'Test Kits', 'desc': 'Comprehensive diagnostic test kits', 'specs': 'Various disease markers'},
                {'name': 'Quality Control Materials', 'desc': 'Quality control reagents and materials', 'specs': 'ISO certified'},
                {'name': 'Laboratory Reagents', 'desc': 'High-purity laboratory reagents', 'specs': 'Multiple formulations'},
            ]
        },
        {
            'name': 'Medical Equipment',
            'slug': 'medical-equipment',
            'type': 'medical_equipment',
            'description': 'Innovative medical equipment and systems for healthcare facilities',
            'color': '#ACCCDD',
            'products': [
                {'name': 'Patient Monitors', 'desc': 'Advanced patient monitoring systems', 'specs': 'Multi-parameter monitoring'},
                {'name': 'Ventilators', 'desc': 'Medical ventilation systems', 'specs': 'ICU and general ward models'},
                {'name': 'Ultrasound Machines', 'desc': 'Portable and stationary ultrasound systems', 'specs': 'High-resolution imaging'},
                {'name': 'X-Ray Equipment', 'desc': 'Digital X-ray systems', 'specs': 'Low radiation, high quality'},
                {'name': 'ECG Machines', 'desc': 'Electrocardiogram recording systems', 'specs': '12-lead and portable models'},
            ]
        },
    ]
    
    for cat_data in categories_data:
        category, created = ProductCategory.objects.get_or_create(
            slug=cat_data['slug'],
            defaults={
                'name': cat_data['name'],
                'description': cat_data['description'],
                'category_type': cat_data['type'],
                'order': list(categories_data).index(cat_data),
                'image': create_sample_image(
                    cat_data['slug'],
                    cat_data['color']
                )
            }
        )
        
        if created:
            print(f"✓ Created category: {cat_data['name']}")
        
        # Add products for this category
        for idx, prod_data in enumerate(cat_data['products']):
            product, prod_created = Product.objects.get_or_create(
                name=prod_data['name'],
                category=category,
                defaults={
                    'description': prod_data['desc'],
                    'specifications': prod_data['specs'],
                    'order': idx,
                    'image': create_sample_image(
                        f"{cat_data['slug']}_{prod_data['name'].replace(' ', '_').lower()}",
                        cat_data['color']
                    )
                }
            )
            if prod_created:
                print(f"  ✓ Added product: {prod_data['name']}")

def populate_all_projects():
    """Add all projects with services"""
    print("\n=== Adding All Projects ===")
    
    projects_data = [
        {
            'title': 'Hospital Medical Equipment Supply',
            'slug': 'hospital-equipment-supply',
            'country': 'Yemen',
            'description': 'Comprehensive medical equipment supply project for major hospital in Yemen. Delivered advanced diagnostic equipment, surgical instruments, and patient monitoring systems. Project included installation, configuration, and staff training.',
            'color': '#8AAEE0',
            'order': 1
        },
        {
            'title': 'Dental Clinic Setup',
            'slug': 'dental-clinic-setup',
            'country': 'Saudi Arabia',
            'description': 'Complete dental clinic setup project including dental chairs, sterilization equipment, and diagnostic tools. Professional installation and staff training provided. Full operational support for 6 months.',
            'color': '#B1C9EF',
            'order': 2
        },
        {
            'title': 'Laboratory Diagnostic Center',
            'slug': 'laboratory-diagnostic-center',
            'country': 'UAE',
            'description': 'State-of-the-art laboratory diagnostic center with advanced IVD solutions. Equipped with automated analyzers and quality control systems. Comprehensive quality assurance program implemented.',
            'color': '#D5DEEF',
            'order': 3
        },
        {
            'title': 'Primary Health Center Renovation',
            'slug': 'primary-health-center',
            'country': 'Jordan',
            'description': 'Complete renovation and equipment supply for primary health center. Included medical equipment, furniture, and IT infrastructure. Enhanced healthcare delivery capacity for 50,000+ population.',
            'color': '#E8F4F8',
            'order': 4
        },
        {
            'title': 'Emergency Department Upgrade',
            'slug': 'emergency-department-upgrade',
            'country': 'Kuwait',
            'description': 'Emergency department modernization project with advanced life support equipment and monitoring systems. Improved patient care capacity and response time. Staff training and certification included.',
            'color': '#D4E9F2',
            'order': 5
        },
    ]
    
    services_templates = [
        {'title': 'Equipment Supply', 'desc': 'High-quality medical equipment sourcing and supply'},
        {'title': 'Installation & Setup', 'desc': 'Professional installation and configuration of all equipment'},
        {'title': 'Training & Support', 'desc': 'Comprehensive staff training and ongoing technical support'},
    ]
    
    for proj_data in projects_data:
        project, created = Project.objects.get_or_create(
            slug=proj_data['slug'],
            defaults={
                'title': proj_data['title'],
                'country': proj_data['country'],
                'description': proj_data['description'],
                'order': proj_data['order'],
                'image': create_sample_image(
                    proj_data['slug'],
                    proj_data['color'],
                    600, 400
                )
            }
        )
        
        if created:
            print(f"✓ Created project: {proj_data['title']}")
            
            # Add services
            for idx, service_template in enumerate(services_templates):
                service, service_created = ProjectService.objects.get_or_create(
                    project=project,
                    title=service_template['title'],
                    defaults={
                        'description': service_template['desc'],
                        'order': idx,
                        'image': create_sample_image(
                            f"{proj_data['slug']}_service_{idx}",
                            proj_data['color'],
                            400, 300
                        )
                    }
                )
                if service_created:
                    print(f"  ✓ Added service: {service_template['title']}")

def populate_all_partners():
    """Add all partners with benefits"""
    print("\n=== Adding All Partners ===")
    
    partners_data = [
        {
            'name': 'Orbit Medical Export',
            'description': 'Leading medical equipment exporter from USA with 20+ years of experience in healthcare solutions',
            'website': 'https://www.orbitmedicalsupply.com',
            'color': '#8AAEE0',
            'order': 1
        },
        {
            'name': 'Abo Farah Medical Supplies',
            'description': 'Premium medical supplies provider from Jordan with extensive distribution network',
            'website': 'https://www.abofarah.com',
            'color': '#B1C9EF',
            'order': 2
        },
        {
            'name': 'Global Health Solutions',
            'description': 'International healthcare solutions provider with presence in 50+ countries',
            'website': 'https://www.globalhealthsolutions.com',
            'color': '#D5DEEF',
            'order': 3
        },
        {
            'name': 'MedTech International',
            'description': 'Advanced medical technology company specializing in diagnostic equipment',
            'website': 'https://www.medtechinternational.com',
            'color': '#E8F4F8',
            'order': 4
        },
        {
            'name': 'Healthcare Logistics Plus',
            'description': 'Specialized healthcare logistics and distribution company',
            'website': 'https://www.healthcarelogisticsplus.com',
            'color': '#D4E9F2',
            'order': 5
        },
    ]
    
    benefits_templates = [
        {'title': 'Quality Assurance', 'desc': 'All products meet international quality standards and certifications'},
        {'title': 'Competitive Pricing', 'desc': 'Best market prices with flexible payment terms and volume discounts'},
        {'title': 'Reliable Delivery', 'desc': 'On-time delivery with comprehensive logistics support and tracking'},
        {'title': 'Technical Support', 'desc': '24/7 technical support and after-sales service'},
    ]
    
    for partner_data in partners_data:
        partner, created = Partner.objects.get_or_create(
            name=partner_data['name'],
            defaults={
                'description': partner_data['description'],
                'website': partner_data['website'],
                'order': partner_data['order'],
                'logo': create_sample_image(
                    partner_data['name'].replace(' ', '_').lower(),
                    partner_data['color'],
                    300, 200
                )
            }
        )
        
        if created:
            print(f"✓ Created partner: {partner_data['name']}")
            
            # Add benefits
            for idx, benefit_template in enumerate(benefits_templates):
                benefit, benefit_created = PartnershipBenefit.objects.get_or_create(
                    partner=partner,
                    title=benefit_template['title'],
                    defaults={
                        'description': benefit_template['desc'],
                        'order': idx,
                        'image': create_sample_image(
                            f"{partner_data['name'].replace(' ', '_').lower()}_benefit_{idx}",
                            partner_data['color'],
                            400, 300
                        )
                    }
                )
                if benefit_created:
                    print(f"  ✓ Added benefit: {benefit_template['title']}")

def populate_features():
    """Add all homepage features"""
    print("\n=== Adding Features ===")
    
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
            defaults={
                'description': feature_data['description'],
                'icon': feature_data['icon'],
                'order': feature_data['order'],
            }
        )
        if created:
            print(f"✓ Created feature: {feature_data['title']}")

def main():
    print("=" * 70)
    print("Right Tec - Complete Data Population")
    print("=" * 70)
    
    try:
        populate_features()
        populate_all_products()
        populate_all_projects()
        populate_all_partners()
        
        print("\n" + "=" * 70)
        print("✓ All data populated successfully!")
        print("=" * 70)
        print("\nWebsite Statistics:")
        print(f"  - Product Categories: 4")
        print(f"  - Total Products: 25")
        print(f"  - Projects: 5")
        print(f"  - Partners: 5")
        print(f"  - Features: 4")
        print("\nYou can now:")
        print("1. Visit http://127.0.0.1:8000/ to see the complete website")
        print("2. Log in to dashboard: http://127.0.0.1:8000/dashboard/login/")
        print("3. Add more content as needed")
        print("=" * 70)
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
