from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard, name='dashboard'),
    
    path('products/categories/', views.product_categories_list, name='product_categories_list'),
    path('products/categories/create/', views.product_category_create, name='product_category_create'),
    path('products/categories/<int:pk>/edit/', views.product_category_update, name='product_category_update'),
    path('products/categories/<int:pk>/delete/', views.product_category_delete, name='product_category_delete'),
    
    path('products/', views.products_list, name='products_list'),
    path('products/create/', views.product_create, name='product_create'),
    path('products/<int:pk>/edit/', views.product_update, name='product_update'),
    path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),
    
    path('partners/', views.partners_list, name='partners_list'),
    path('partners/create/', views.partner_create, name='partner_create'),
    path('partners/<int:pk>/edit/', views.partner_update, name='partner_update'),
    path('partners/<int:pk>/delete/', views.partner_delete, name='partner_delete'),
    
    path('partners/benefits/', views.partnership_benefits_list, name='partnership_benefits_list'),
    path('partners/benefits/create/', views.partnership_benefit_create, name='partnership_benefit_create'),
    path('partners/benefits/<int:pk>/edit/', views.partnership_benefit_update, name='partnership_benefit_update'),
    path('partners/benefits/<int:pk>/delete/', views.partnership_benefit_delete, name='partnership_benefit_delete'),
    
    path('projects/', views.projects_list, name='projects_list'),
    path('projects/create/', views.project_create, name='project_create'),
    path('projects/<int:pk>/edit/', views.project_update, name='project_update'),
    path('projects/<int:pk>/delete/', views.project_delete, name='project_delete'),
    
    path('features/', views.features_list, name='features_list'),
    path('features/create/', views.feature_create, name='feature_create'),
    path('features/<int:pk>/edit/', views.feature_update, name='feature_update'),
    path('features/<int:pk>/delete/', views.feature_delete, name='feature_delete'),
    
    path('company-info/', views.company_info, name='company_info'),
]
