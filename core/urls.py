from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/who-we-are/', views.about_who_we_are, name='about_who_we_are'),
    path('about/ceo-message/', views.about_ceo_message, name='about_ceo_message'),
    path('about/business-methodology/', views.about_business_methodology, name='about_business_methodology'),
    path('services/', views.our_services, name='our_services'),
]
