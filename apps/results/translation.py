from modeltranslation.translator import translator, TranslationOptions
from .models import Result

class ResultTranslation(TranslationOptions):
    fields = ('title', 'description')

translator.register(Result, ResultTranslation)
