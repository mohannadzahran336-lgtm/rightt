from django.shortcuts import render
from .models import Partner, PartnershipBenefit


def partners_list(request):
    partners = Partner.objects.all()
    context = {'partners': partners}
    return render(request, 'partners/partners_list.html', context)


def partnership_benefits(request):
    benefits = PartnershipBenefit.objects.all()
    context = {'benefits': benefits}
    return render(request, 'partners/partnership_benefits.html', context)


def partners_list_full(request):
    partners = Partner.objects.all()
    context = {'partners': partners}
    return render(request, 'partners/partners_list_full.html', context)


def benefits_list_full(request):
    benefits = PartnershipBenefit.objects.all()
    context = {'benefits': benefits}
    return render(request, 'partners/benefits_list_full.html', context)
