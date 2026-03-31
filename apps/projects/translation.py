from modeltranslation.translator import translator, TranslationOptions
from .models import Project

class ProjectTranslation(TranslationOptions):
    fields = ('title', 'description')

translator.register(Project, ProjectTranslation)
