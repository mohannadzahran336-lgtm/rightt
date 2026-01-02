from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_http_methods

from products.models import Product, ProductCategory
from partners.models import Partner, PartnershipBenefit
from projects.models import Project, ProjectService
from core.models import Feature, CompanyInfo

from .forms import (
    ProductCategoryForm, ProductForm, PartnerForm, PartnershipBenefitForm,
    ProjectForm, ProjectServiceForm, FeatureForm, CompanyInfoForm
)


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard:dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'dashboard/login.html')


def logout_view(request):
    logout(request)
    return redirect('core:home')


@login_required(login_url='dashboard:login')
def dashboard(request):
    stats = {
        'products': Product.objects.count(),
        'categories': ProductCategory.objects.count(),
        'partners': Partner.objects.count(),
        'projects': Project.objects.count(),
    }
    context = {'stats': stats}
    return render(request, 'dashboard/dashboard.html', context)


@login_required(login_url='dashboard:login')
def product_categories_list(request):
    categories = ProductCategory.objects.all()
    context = {'categories': categories}
    return render(request, 'dashboard/products/categories_list.html', context)


@login_required(login_url='dashboard:login')
def product_category_create(request):
    if request.method == 'POST':
        form = ProductCategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully')
            return redirect('dashboard:product_categories_list')
    else:
        form = ProductCategoryForm()
    
    context = {'form': form, 'title': 'Create Category'}
    return render(request, 'dashboard/products/category_form.html', context)


@login_required(login_url='dashboard:login')
def product_category_update(request, pk):
    category = get_object_or_404(ProductCategory, pk=pk)
    if request.method == 'POST':
        form = ProductCategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully')
            return redirect('dashboard:product_categories_list')
    else:
        form = ProductCategoryForm(instance=category)
    
    context = {'form': form, 'title': 'Edit Category', 'object': category}
    return render(request, 'dashboard/products/category_form.html', context)


@login_required(login_url='dashboard:login')
@require_http_methods(["POST"])
def product_category_delete(request, pk):
    category = get_object_or_404(ProductCategory, pk=pk)
    category.delete()
    messages.success(request, 'Category deleted successfully')
    return redirect('dashboard:product_categories_list')


@login_required(login_url='dashboard:login')
def products_list(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'dashboard/products/products_list.html', context)


@login_required(login_url='dashboard:login')
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product created successfully')
            return redirect('dashboard:products_list')
    else:
        form = ProductForm()
    
    context = {'form': form, 'title': 'Create Product'}
    return render(request, 'dashboard/products/product_form.html', context)


@login_required(login_url='dashboard:login')
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully')
            return redirect('dashboard:products_list')
    else:
        form = ProductForm(instance=product)
    
    context = {'form': form, 'title': 'Edit Product', 'object': product}
    return render(request, 'dashboard/products/product_form.html', context)


@login_required(login_url='dashboard:login')
@require_http_methods(["POST"])
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.success(request, 'Product deleted successfully')
    return redirect('dashboard:products_list')


@login_required(login_url='dashboard:login')
def partners_list(request):
    partners = Partner.objects.all()
    context = {'partners': partners}
    return render(request, 'dashboard/partners/partners_list.html', context)


@login_required(login_url='dashboard:login')
def partner_create(request):
    if request.method == 'POST':
        form = PartnerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Partner created successfully')
            return redirect('dashboard:partners_list')
    else:
        form = PartnerForm()
    
    context = {'form': form, 'title': 'Create Partner'}
    return render(request, 'dashboard/partners/partner_form.html', context)


@login_required(login_url='dashboard:login')
def partner_update(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    if request.method == 'POST':
        form = PartnerForm(request.POST, request.FILES, instance=partner)
        if form.is_valid():
            form.save()
            messages.success(request, 'Partner updated successfully')
            return redirect('dashboard:partners_list')
    else:
        form = PartnerForm(instance=partner)
    
    context = {'form': form, 'title': 'Edit Partner', 'object': partner}
    return render(request, 'dashboard/partners/partner_form.html', context)


@login_required(login_url='dashboard:login')
@require_http_methods(["POST"])
def partner_delete(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    partner.delete()
    messages.success(request, 'Partner deleted successfully')
    return redirect('dashboard:partners_list')


@login_required(login_url='dashboard:login')
def partnership_benefits_list(request):
    benefits = PartnershipBenefit.objects.all()
    context = {'benefits': benefits}
    return render(request, 'dashboard/partners/benefits_list.html', context)


@login_required(login_url='dashboard:login')
def partnership_benefit_create(request):
    if request.method == 'POST':
        form = PartnershipBenefitForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Benefit created successfully')
            return redirect('dashboard:partnership_benefits_list')
    else:
        form = PartnershipBenefitForm()
    
    context = {'form': form, 'title': 'Create Benefit'}
    return render(request, 'dashboard/partners/benefit_form.html', context)


@login_required(login_url='dashboard:login')
def partnership_benefit_update(request, pk):
    benefit = get_object_or_404(PartnershipBenefit, pk=pk)
    if request.method == 'POST':
        form = PartnershipBenefitForm(request.POST, request.FILES, instance=benefit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Benefit updated successfully')
            return redirect('dashboard:partnership_benefits_list')
    else:
        form = PartnershipBenefitForm(instance=benefit)
    
    context = {'form': form, 'title': 'Edit Benefit', 'object': benefit}
    return render(request, 'dashboard/partners/benefit_form.html', context)


@login_required(login_url='dashboard:login')
@require_http_methods(["POST"])
def partnership_benefit_delete(request, pk):
    benefit = get_object_or_404(PartnershipBenefit, pk=pk)
    benefit.delete()
    messages.success(request, 'Benefit deleted successfully')
    return redirect('dashboard:partnership_benefits_list')


@login_required(login_url='dashboard:login')
def projects_list(request):
    projects = Project.objects.all()
    context = {'projects': projects}
    return render(request, 'dashboard/projects/projects_list.html', context)


@login_required(login_url='dashboard:login')
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Project created successfully')
            return redirect('dashboard:projects_list')
    else:
        form = ProjectForm()
    
    context = {'form': form, 'title': 'Create Project'}
    return render(request, 'dashboard/projects/project_form.html', context)


@login_required(login_url='dashboard:login')
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Project updated successfully')
            return redirect('dashboard:projects_list')
    else:
        form = ProjectForm(instance=project)
    
    context = {'form': form, 'title': 'Edit Project', 'object': project}
    return render(request, 'dashboard/projects/project_form.html', context)


@login_required(login_url='dashboard:login')
@require_http_methods(["POST"])
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.delete()
    messages.success(request, 'Project deleted successfully')
    return redirect('dashboard:projects_list')


@login_required(login_url='dashboard:login')
def features_list(request):
    features = Feature.objects.all()
    context = {'features': features}
    return render(request, 'dashboard/features/features_list.html', context)


@login_required(login_url='dashboard:login')
def feature_create(request):
    if request.method == 'POST':
        form = FeatureForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Feature created successfully')
            return redirect('dashboard:features_list')
    else:
        form = FeatureForm()
    
    context = {'form': form, 'title': 'Create Feature'}
    return render(request, 'dashboard/features/feature_form.html', context)


@login_required(login_url='dashboard:login')
def feature_update(request, pk):
    feature = get_object_or_404(Feature, pk=pk)
    if request.method == 'POST':
        form = FeatureForm(request.POST, instance=feature)
        if form.is_valid():
            form.save()
            messages.success(request, 'Feature updated successfully')
            return redirect('dashboard:features_list')
    else:
        form = FeatureForm(instance=feature)
    
    context = {'form': form, 'title': 'Edit Feature', 'object': feature}
    return render(request, 'dashboard/features/feature_form.html', context)


@login_required(login_url='dashboard:login')
@require_http_methods(["POST"])
def feature_delete(request, pk):
    feature = get_object_or_404(Feature, pk=pk)
    feature.delete()
    messages.success(request, 'Feature deleted successfully')
    return redirect('dashboard:features_list')


@login_required(login_url='dashboard:login')
def company_info(request):
    company = CompanyInfo.objects.first()
    if not company:
        company = CompanyInfo.objects.create()
    
    if request.method == 'POST':
        form = CompanyInfoForm(request.POST, request.FILES, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company information updated successfully')
            return redirect('dashboard:company_info')
    else:
        form = CompanyInfoForm(instance=company)
    
    context = {'form': form, 'title': 'Company Information'}
    return render(request, 'dashboard/company_info.html', context)
