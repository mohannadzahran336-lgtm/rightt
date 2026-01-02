from django.shortcuts import render
from products.models import Product
from partners.models import Partner
from projects.models import Project
from .models import Feature, CompanyInfo


def home(request):
    features = Feature.objects.all()
    company = CompanyInfo.objects.first()
    projects = (
        Project.objects.filter(slug__in=['yemen', 'somaliland'])
        .prefetch_related('services')
        .order_by('order')
    )
    
    context = {
        'features': features,
        'company': company,
        'projects': projects,
    }
    return render(request, 'core/home.html', context)


def about_who_we_are(request):
    company = CompanyInfo.objects.first()
    context = {'company': company}
    return render(request, 'core/about_who_we_are.html', context)


def about_ceo_message(request):
    company = CompanyInfo.objects.first()
    context = {'company': company}
    return render(request, 'core/about_ceo_message.html', context)


def about_business_methodology(request):
    company = CompanyInfo.objects.first()
    context = {'company': company}
    return render(request, 'core/about_business_methodology.html', context)


def our_services(request):
    return render(request, 'core/our_services.html')
