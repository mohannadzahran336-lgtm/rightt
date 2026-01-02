from django.shortcuts import render, get_object_or_404
from .models import ProductCategory, Product


def products_list(request):
    categories = ProductCategory.objects.all()
    context = {'categories': categories}
    return render(request, 'products/products_list.html', context)


def product_category_detail(request, slug):
    category = get_object_or_404(ProductCategory, slug=slug)
    products = category.products.all()
    context = {
        'category': category,
        'products': products,
    }
    return render(request, 'products/category_detail.html', context)


def medical_supplies_detail(request):
    return render(request, 'products/medical_supplies_detail.html')


def dental_solutions_detail(request):
    return render(request, 'products/dental_solutions_detail.html')


def ivd_solutions_detail(request):
    return render(request, 'products/ivd_solutions_detail.html')


def medical_equipment_detail(request):
    return render(request, 'products/medical_equipment_detail.html')
