from django.urls import path
from . import views

app_name = 'partners'

urlpatterns = [
    path('', views.partners_list_full, name='list'),
    path('benefits/', views.benefits_list_full, name='benefits'),
]
