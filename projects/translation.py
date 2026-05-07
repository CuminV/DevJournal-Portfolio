from modeltranslation.translator import register, TranslationOptions
from .models import Project

@register(Project)
class ProjectTranslationOptions(TranslationOptions):
    fields = ('short_description', 'project_target', 'main_functionality', 'project_architecture')
    
