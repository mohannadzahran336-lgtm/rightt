from django.contrib import admin
from .models import CompanyInfo, Feature


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'email')
    fieldsets = (
        ('Company Details', {
            'fields': ('name', 'location', 'license_number', 'logo')
        }),
        ('Leadership', {
            'fields': ('ceo_name',)
        }),
        ('Contact Information', {
            'fields': ('phone', 'whatsapp', 'email', 'email_secondary', 'website')
        }),
        ('Company Description', {
            'fields': ('mission', 'vision')
        }),
    )


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Feature Details', {
            'fields': ('title', 'description', 'icon', 'order')
        }),
    )
