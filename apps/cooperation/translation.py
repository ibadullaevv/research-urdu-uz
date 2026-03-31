from modeltranslation.translator import translator, TranslationOptions
from .models import Partner, Memorandum

class PartnerTranslation(TranslationOptions):
    fields = ('name', 'description')

class MemorandumTranslation(TranslationOptions):
    fields = ('title', 'description')

translator.register(Partner, PartnerTranslation)
translator.register(Memorandum, MemorandumTranslation)
