from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('yemen/', views.yemen_project, name='yemen'),
    path('somaliland/', views.somaliland_project, name='somaliland'),
    path('<slug:slug>/', views.project_detail, name='detail'),
]
