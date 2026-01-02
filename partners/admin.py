from django.contrib import admin
from .models import Partner, PartnershipBenefit


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Partner Details', {
            'fields': ('name', 'logo', 'description', 'website', 'order')
        }),
    )


@admin.register(PartnershipBenefit)
class PartnershipBenefitAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Benefit Details', {
            'fields': ('title', 'description', 'image', 'order')
        }),
    )
