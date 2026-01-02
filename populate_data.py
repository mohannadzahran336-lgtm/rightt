#!/usr/bin/env python
"""
Script to populate initial data for Right Tec application
"""

import os
import django
from django.core.files.base import ContentFile
from PIL import Image
from io import BytesIO
from django.conf import settings
from django.utils.text import slugify
from django.core.files import File
import glob

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import ProductCategory, Product
from partners.models import Partner, PartnershipBenefit
from projects.models import Project, ProjectService

def create_sample_image(name, color):
    """Create a sample image with given color"""
    img = Image.new('RGB', (400, 300), color=color)
    img_io = BytesIO()
    img.save(img_io, 'JPEG')
    img_io.seek(0)
    return ContentFile(img_io.read(), name=f'{name}.jpg')


def open_image_file(*relative_paths):
    """Try to open an existing image file from media/ or img/ and return a Django File, else None."""
    base_dir = getattr(settings, 'BASE_DIR', os.path.dirname(os.path.abspath(__file__)))
    candidates = []
    for rel in relative_paths:
        if not rel:
            continue
        # Search under media
        candidates.append(os.path.join(base_dir, 'media', rel))
        # Search under project root for legacy img
        candidates.append(os.path.join(base_dir, rel))
        # Search under legacy img/ explicitly
        if not rel.startswith('img'):
            candidates.append(os.path.join(base_dir, 'img', rel))
    for path in candidates:
        if os.path.exists(path) and os.path.isfile(path):
            try:
                return File(open(path, 'rb'))
            except Exception:
                continue
    return None


def ensure_categories():
    """Ensure core product categories exist with a representative image if available."""
    categories = [
        {
            'name': 'Heart Supplies',
            'slug': 'medical-supplies',
            'category_type': 'medical_supplies',
            'image_rel': 'products/categories/04.png',
            'order': 1,
            'description': 'Medical supplies and consumables',
        },
        {
            'name': 'Dental Solutions',
            'slug': 'dental-solutions',
            'category_type': 'dental_solutions',
            'image_rel': 'products/dental-solutions_dental_chairs.jpg',
            'order': 2,
            'description': 'Dental equipment and supplies',
        },
        {
            'name': 'IVD Solutions',
            'slug': 'ivd-solutions',
            'category_type': 'ivd_solutions',
            'image_rel': 'products/ivd-solutions_test_kits.jpg',
            'order': 3,
            'description': 'In-vitro diagnostic solutions',
        },
        {
            'name': 'Medical Equipment',
            'slug': 'medical-equipment',
            'category_type': 'medical_equipment',
            'image_rel': 'img/Medical Equipment6.jpg',
            'order': 4,
            'description': 'Clinical and hospital equipment',
        },
    ]
    for data in categories:
        cat, created = ProductCategory.objects.get_or_create(
            slug=data['slug'],
            defaults={
                'name': data['name'],
                'description': data['description'],
                'category_type': data['category_type'],
                'order': data['order'],
            }
        )
        # Assign image if missing
        if not cat.image:
            f = open_image_file(data['image_rel'])
            if f:
                cat.image.save(os.path.basename(data['image_rel']), f, save=True)
        # Save any updates made to defaults if object existed
        if not created:
            updated = False
            for field in ['name', 'description', 'category_type', 'order']:
                if getattr(cat, field) != data[field]:
                    setattr(cat, field, data[field])
                    updated = True
            if updated:
                cat.save()

def populate_products():
    """Populate products for all categories using original images where possible."""
    print("\n4. Adding products per category...")

    ensure_categories()

    # Define requested items per category
    items = {
        'medical-supplies': [
            'Wound Care Solutions',
            'Surgical Gloves',
            'Surgical and Acute Care',
            'Patient Protection',
            'Orthopedic Care and Rehabilitation',
            'Newborns and Blood Vessels',
            'IV Accessories',
            '3M Surgical Solutions',
        ],
        'dental-solutions': [
            'Dental Instruments',
            'Rotary Instruments',
            'Restorative Materials',
            'Provisional Materials',
            'Prosthetic Materials',
            'Lab Workstations',
            'IT Healthcare Solutions',
            'Dental Lab',
            'Clinic Cabinets',
        ],
        'ivd-solutions': [
            'Urine Analysis',
            'Unity Real Time Software',
            'Quality Controls',
            'Molecular',
            'Microbiology',
            'Industrial',
            'Immunoassay & Hormones',
            'Histopathology',
            'General Lab',
            'Digital Pathology',
            'Clinical Chemistry',
            'Blood Gas Analyzer "POC"',
            'Blood Bank',
        ],
        'medical-equipment': [
            'CCS (Clinical Care Solutions)',
            'Public Access Solutions',
            'Emergency Medical Solutions – EMS',
            'Clinical Accessories & Supplies',
            'Critical Care Solutions – CCU',
            'Anaesthesia & Respiratory Solutions – ARC',
            'Maternity Infant Care Solutions – MIC',
            'Diagnostic Cardiology Solutions – DCAR',
            'Operating Room Solutions – OR',
            'Pharmacy Automation Solutions – PA',
            'Infection Prevention Technologies – IPT',
            'Surgical Instruments – SI',
            'Gastroenterology Solutions – GI',
        ],
    }

    # Simple per-category fallback image (existing originals)
    fallbacks = {
        'medical-supplies': 'products/sterile_syringes.jpg',
        'dental-solutions': 'products/dental-solutions_dental_chairs.jpg',
        'ivd-solutions': 'products/ivd-solutions_test_kits.jpg',
        'medical-equipment': 'products/medical-equipment_patient_monitors.jpg',
    }

    # Optional explicit overrides for some names -> image relative path
    overrides = {
        'Surgical Gloves': 'products/surgical_gloves.jpg',
        'Wound Care Solutions': 'products/bandages__dressings.jpg',
        'IV Accessories': 'products/iv_infusion_sets.jpg',
        'Dental Lab': 'img/Dental-Lab.png',
        'Orthopedic Care and Rehabilitation': 'img/Orthopedic-and-rehabilitation-care1.png',
    }

    for slug in items:
        try:
            category = ProductCategory.objects.get(slug=slug)
        except ProductCategory.DoesNotExist:
            print(f"  ! Category missing: {slug}. Skipping.")
            continue

        for idx, name in enumerate(items[slug], start=1):
            # Determine image
            image_file = None
            if name in overrides:
                image_file = open_image_file(overrides[name])
            if not image_file:
                # Try to find a matching file in media/products by tokens
                tokens = [t for t in slugify(name).replace('-', '_').split('_') if t]
                media_products_dir = os.path.join(getattr(settings, 'BASE_DIR', os.getcwd()), 'media', 'products')
                if os.path.isdir(media_products_dir):
                    all_files = [
                        os.path.relpath(os.path.join(root, f), start=os.path.join(getattr(settings, 'BASE_DIR', os.getcwd()), 'media'))
                        for root, _, files in os.walk(media_products_dir)
                        for f in files
                    ]
                    best = None
                    for rel in all_files:
                        fname = os.path.basename(rel).lower()
                        if all(t in fname for t in tokens if len(t) > 2):
                            best = rel
                            break
                    if best:
                        image_file = open_image_file(best)
            if not image_file:
                # Fallback per category
                image_file = open_image_file(fallbacks.get(slug))

            # Create or update product
            defaults = {
                'description': name,
                'specifications': '',
                'order': idx,
            }
            created = False
            product = Product.objects.filter(category=category, name=name).order_by('id').first()
            if not product:
                product = Product(category=category, name=name, **defaults)
                product.save()
                created = True
            updated = False
            # Assign image if missing
            if image_file and not product.image:
                filename = os.path.basename(fallbacks.get(slug)) if slug in fallbacks else f"{slugify(name)}.jpg"
                product.image.save(filename, image_file, save=True)
            # Update order/description if changed
            for f in ['description', 'specifications', 'order']:
                if getattr(product, f) != defaults[f]:
                    setattr(product, f, defaults[f])
                    updated = True
            if updated:
                product.save()
            if created:
                print(f"  ✓ Created product: {name} in {category.name}")

def populate_projects():
    """Add sample projects"""
    print("\n5. Adding sample projects...")
    
    projects_data = [
        {
            'title': 'Hospital Medical Equipment Supply',
            'slug': 'hospital-equipment-supply',
            'country': 'Yemen',
            'description': 'Comprehensive medical equipment supply project for major hospital in Yemen. Delivered advanced diagnostic equipment, surgical instruments, and patient monitoring systems.',
            'order': 1
        },
        {
            'title': 'Dental Clinic Setup',
            'slug': 'dental-clinic-setup',
            'country': 'Saudi Arabia',
            'description': 'Complete dental clinic setup project including dental chairs, sterilization equipment, and diagnostic tools. Professional installation and staff training provided.',
            'order': 2
        },
        {
            'title': 'Laboratory Diagnostic Center',
            'slug': 'laboratory-diagnostic-center',
            'country': 'UAE',
            'description': 'State-of-the-art laboratory diagnostic center with advanced IVD solutions. Equipped with automated analyzers and quality control systems.',
            'order': 3
        },
    ]
    
    for project_data in projects_data:
        project, created = Project.objects.get_or_create(
            slug=project_data['slug'],
            defaults={
                'title': project_data['title'],
                'country': project_data['country'],
                'description': project_data['description'],
                'order': project_data['order'],
                'image': create_sample_image(
                    project_data['slug'],
                    ('#8AAEE0', '#B1C9EF', '#D5DEEF')[project_data['order']-1]
                )
            }
        )
        if created:
            print(f"  ✓ Created project: {project_data['title']}")
            
            # Add services for each project
            services_data = [
                {
                    'title': 'Equipment Supply',
                    'description': 'High-quality medical equipment sourcing and supply',
                    'order': 1
                },
                {
                    'title': 'Installation & Setup',
                    'description': 'Professional installation and configuration of all equipment',
                    'order': 2
                },
                {
                    'title': 'Training & Support',
                    'description': 'Comprehensive staff training and ongoing technical support',
                    'order': 3
                },
            ]
            
            for service_data in services_data:
                service, service_created = ProjectService.objects.get_or_create(
                    project=project,
                    title=service_data['title'],
                    defaults={
                        'description': service_data['description'],
                        'order': service_data['order'],
                        'image': create_sample_image(
                            f"{project_data['slug']}_service_{service_data['order']}",
                            ('#E8F4F8', '#D4E9F2', '#C0DDE8')[service_data['order']-1]
                        )
                    }
                )
                if service_created:
                    print(f"    ✓ Added service: {service_data['title']}")

def populate_yemen_and_somaliland_projects():
    """Create/update YEMEN and SOMALILAND projects and their services using existing images from img/."""
    print("\n5.a Adding YEMEN & SOMALILAND projects...")

    projects_data = [
        {
            'title': 'YEMEN',
            'slug': 'yemen',
            'country': 'YEMEN',
            'description': 'Some of our projects in YEMEN.',
            'order': 1,
            'image_rel': 'img/YEMEN.png',
            'services': [
                {
                    'title': 'preparation Cath Lap at Lebanon Hospital',
                    'description': 'preparation Cath Lap at Lebanon Hospital',
                    'order': 1,
                    'image_rel': 'img/lebanon.jpg',
                },
                {
                    'title': 'preparation Cath Lap at Azal Hospital',
                    'description': 'preparation Cath Lap at Azal Hospital',
                    'order': 2,
                    'image_rel': 'img/hospital.jpg',
                },
                {
                    'title': 'Preparation Cath Lap Operations and ICU at French Yemeni hospital',
                    'description': 'Preparation Cath Lap Operations and ICU at French Yemeni hospital',
                    'order': 3,
                    'image_rel': 'img/fransh.jpg',
                },
                {
                    'title': 'Preparation Cath Lap at Dr Hashem hospital',
                    'description': 'Preparation Cath Lap at Dr Hashem hospital',
                    'order': 4,
                    'image_rel': 'img/Hesh.jpg',
                },
                {
                    'title': 'Contract with ALthorah hospital to run Cath Lap department',
                    'description': 'Contract with ALthorah hospital to run Cath Lap department',
                    'order': 5,
                    'image_rel': 'img/dep.jpg',
                },
                {
                    'title': 'preparation Cath Lap at Modern European Hospital',
                    'description': 'preparation Cath Lap at Modern European Hospital',
                    'order': 6,
                    'image_rel': 'img/Eru.jpg',
                },
            ],
        },
        {
            'title': 'SOMALILAND',
            'slug': 'somaliland',
            'country': 'SOMALILAND',
            'description': 'Some of our projects in SOMALILAND.',
            'order': 2,
            'image_rel': 'img/soma.png',
            'services': [
                {
                    'title': 'We own Heart center at international hospital in Hargeisa',
                    'description': 'We own Heart center at international hospital in Hargeisa',
                    'order': 1,
                    'image_rel': 'img/harg.jpg',
                },
            ],
        },
    ]

    for pdata in projects_data:
        project, _ = Project.objects.get_or_create(
            slug=pdata['slug'],
            defaults={
                'title': pdata['title'],
                'country': pdata['country'],
                'description': pdata['description'],
                'order': pdata['order'],
                'image': create_sample_image(pdata['slug'], '#8AAEE0'),
            }
        )

        # Update fields
        changed = False
        for f in ['title', 'country', 'description', 'order']:
            if getattr(project, f) != pdata[f]:
                setattr(project, f, pdata[f])
                changed = True
        if changed:
            project.save()

        # Ensure project image from img/
        img_file = open_image_file(pdata['image_rel'])
        if img_file:
            project.image.save(os.path.basename(pdata['image_rel']), img_file, save=True)

        # Create/update services
        for sdata in pdata['services']:
            service, _ = ProjectService.objects.get_or_create(
                project=project,
                title=sdata['title'],
                defaults={
                    'description': sdata['description'],
                    'order': sdata['order'],
                    'image': create_sample_image(f"{pdata['slug']}_{sdata['order']}", '#B1C9EF'),
                }
            )

            s_changed = False
            for f in ['description', 'order']:
                if getattr(service, f) != sdata[f]:
                    setattr(service, f, sdata[f])
                    s_changed = True
            if s_changed:
                service.save()

            s_img_file = open_image_file(sdata['image_rel'])
            if s_img_file:
                service.image.save(os.path.basename(sdata['image_rel']), s_img_file, save=True)

def populate_partners():
    """Add partners using original logos and benefits images when available."""
    print("\n6. Adding sample partners...")
    
    partners_data = [
        {
            'name': 'Abbott',
            'description': 'Global healthcare company specializing in diagnostics, medical devices, and pharmaceuticals',
            'website': 'https://www.abbott.com',
            'order': 1,
            'logo_file': 'img/Abbott.png',
        },
        {
            'name': '3M',
            'description': 'Multinational conglomerate providing medical solutions and healthcare products',
            'website': 'https://www.3m.com',
            'order': 2,
            'logo_file': 'img/3M.png',
        },
        {
            'name': 'Bio-Rad',
            'description': 'Leading manufacturer of clinical diagnostics and life science research products',
            'website': 'https://www.bio-rad.com',
            'order': 3,
            'logo_file': 'img/Bio-rad.png',
        },
        {
            'name': 'Ansell',
            'description': 'Global leader in protection solutions, including medical gloves and safety equipment',
            'website': 'https://www.ansell.com',
            'order': 4,
            'logo_file': 'img/Ansell.png',
        },
        {
            'name': 'ARxIUM',
            'description': 'Innovative pharmacy automation and medication management solutions',
            'website': 'https://www.arxium.com',
            'order': 5,
            'logo_file': 'img/ARxIUM.png',
        },
        {
            'name': 'ATMOS',
            'description': 'Specialized in anesthesia and respiratory care medical equipment',
            'website': 'https://www.atmos-medical.com',
            'order': 6,
            'logo_file': 'img/ATMOS.png',
        },
        {
            'name': 'Bionano Genomics',
            'description': 'Genomic analysis platforms for cytogenetics and cancer research',
            'website': 'https://www.bionanogenomics.com',
            'order': 7,
            'logo_file': 'img/Bionano-Genomics (1).png',
        },
        {
            'name': 'biomerieux',
            'description': 'World leader in microbiology and infectious disease diagnostics',
            'website': 'https://www.biomerieux.com',
            'order': 8,
            'logo_file': 'img/biomerieux-logo.jpeg',
        },
    ]
    
    for partner_data in partners_data:
        partner_slug = slugify(partner_data['name'])
        # Use the specified logo file if available
        logo_file = None
        logo_rel = None
        if 'logo_file' in partner_data:
            logo_file = open_image_file(partner_data['logo_file'])
            logo_rel = partner_data['logo_file']
        # Fallback to default naming
        if not logo_file:
            logo_rel = f"partners/{partner_slug}.jpg"
            logo_file = open_image_file(logo_rel)
        if not logo_file:
            logo_rel = f"partners/{partner_slug.replace('-', '_')}.jpg"
            logo_file = open_image_file(logo_rel)
        if not logo_file:
            # Try png
            logo_rel = f"partners/{partner_slug.replace('-', '_')}.png"
            logo_file = open_image_file(logo_rel)
        defaults = {
            'description': partner_data['description'],
            'website': partner_data['website'],
            'order': partner_data['order'],
        }
        if logo_file:
            # Assign after create
            pass
        partner, created = Partner.objects.get_or_create(
            name=partner_data['name'],
            defaults=defaults,
        )
        # Update defaults if needed
        changed = False
        for f in ['description', 'website', 'order']:
            if getattr(partner, f) != defaults[f]:
                setattr(partner, f, defaults[f])
                changed = True
        if changed:
            partner.save()
        # Assign logo if missing
        if logo_file and not partner.logo:
            partner.logo.save(os.path.basename(logo_rel), logo_file, save=True)
        if created:
            print(f"  ✓ Created partner: {partner_data['name']}")

        # Add up to 4 benefits using existing images if present
        benefit_images = ['001.png', '002.png', '003.png', '004.png']
        for i, (title, desc) in enumerate([
            ('Quality Assurance', 'All products meet international quality standards and certifications'),
            ('Competitive Pricing', 'Best market prices with flexible payment terms'),
            ('Reliable Delivery', 'On-time delivery with comprehensive logistics support'),
            ('Technical Support', '24/7 technical support and after-sales service'),
        ], start=1):
            img_rel = f"benefits/{partner_slug}_benefit_{i}.jpg"
            img_file = open_image_file(img_rel)
            if not img_file:
                img_rel = f"benefits/{partner_slug.replace('-', '_')}_benefit_{i}.jpg"
                img_file = open_image_file(img_rel)
            if not img_file:
                img_rel = f"benefits/{partner_slug.replace('-', '_')}_benefit_{i}.png"
                img_file = open_image_file(img_rel)
            # Use numbered images from img/ directory as fallback
            if not img_file and i <= len(benefit_images):
                img_rel = f"img/{benefit_images[i-1]}"
                img_file = open_image_file(img_rel)
            benefit, benefit_created = PartnershipBenefit.objects.get_or_create(
                partner=partner,
                title=title,
                defaults={
                    'description': desc,
                    'order': i,
                }
            )
            if img_file and not benefit.image:
                benefit.image.save(os.path.basename(img_rel), img_file, save=True)
            if benefit_created:
                print(f"    ✓ Added benefit: {title}")

def main():
    print("=" * 60)
    print("Right Tec - Populating Sample Data")
    print("=" * 60)
    
    try:
        populate_yemen_and_somaliland_projects()
        populate_products()
        populate_projects()
        populate_partners()
        
        print("\n" + "=" * 60)
        print("✓ Sample data populated successfully!")
        print("=" * 60)
        print("\nYou can now:")
        print("1. Visit http://127.0.0.1:8000/ to see the website")
        print("2. Log in to dashboard: http://127.0.0.1:8000/dashboard/login/")
        print("3. Add more products, projects, and partners as needed")
        print("=" * 60)
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
