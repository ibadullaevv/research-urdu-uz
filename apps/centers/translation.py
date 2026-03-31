from modeltranslation.translator import translator, TranslationOptions
from .models import Center

class CenterTranslation(TranslationOptions):
    fields = ('name', 'mission', 'goals', 'structure', 'development_plan')

translator.register(Center, CenterTranslation)
