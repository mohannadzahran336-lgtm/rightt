from django.shortcuts import render, get_object_or_404
from .models import Project, ProjectService


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    services = project.services.all()
    context = {
        'project': project,
        'services': services,
    }
    return render(request, 'projects/project_detail.html', context)


def yemen_project(request):
    return render(request, 'projects/yemen_project.html')


def somaliland_project(request):
    return render(request, 'projects/somaliland_project.html')
