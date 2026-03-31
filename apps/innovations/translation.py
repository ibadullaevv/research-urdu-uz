from modeltranslation.translator import translator, TranslationOptions
from .models import Innovation

class InnovationTranslation(TranslationOptions):
    fields = ('title', 'description')

translator.register(Innovation, InnovationTranslation)
