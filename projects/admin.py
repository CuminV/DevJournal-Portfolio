from django.contrib import admin
from .models import Project, Technology, ProjectImage
from modeltranslation.admin import TranslationAdmin


class ProjectAdmin(TranslationAdmin):
    list_display = ['title', 'created_at', 'updated_at']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['technologies']

admin.site.register(Project, ProjectAdmin)

@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ['project', 'image']
    
