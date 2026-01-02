from django.contrib import admin
from .models import Project, ProjectService


class ProjectServiceInline(admin.TabularInline):
    model = ProjectService
    extra = 0
    ordering = ('order',)
    fields = ('order', 'title', 'description', 'image')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'country', 'order')
    list_editable = ('order',)
    list_filter = ('country',)
    search_fields = ('title', 'country', 'description')
    ordering = ('order',)
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectServiceInline]
    fieldsets = (
        ('Project Details', {
            'fields': ('title', 'slug', 'country', 'description', 'image', 'order')
        }),
    )
