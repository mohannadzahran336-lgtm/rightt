from django.contrib import admin
from .models import ProductCategory, Product


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category_type', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Category Details', {
            'fields': ('name', 'slug', 'category_type', 'description', 'image', 'order')
        }),
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'order')
    list_filter = ('category',)
    list_editable = ('order',)
    fieldsets = (
        ('Product Details', {
            'fields': ('name', 'category', 'description', 'image', 'specifications', 'order')
        }),
    )
