from modeltranslation.translator import translator, TranslationOptions
from .models import ResearchDirection

class ResearchDirectionTranslation(TranslationOptions):
    fields = ('name', 'description')

translator.register(ResearchDirection, ResearchDirectionTranslation)
