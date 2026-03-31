from modeltranslation.translator import translator, TranslationOptions
from .models import Service

class ServiceTranslation(TranslationOptions):
    fields = ('title', 'description')

translator.register(Service, ServiceTranslation)
