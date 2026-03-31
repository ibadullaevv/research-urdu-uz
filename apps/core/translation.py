from modeltranslation.translator import translator, TranslationOptions
from .models import Banner, AboutCenter, ContactInfo


class BannerTranslation(TranslationOptions):
    fields = ('title', 'subtitle')

class AboutCenterTranslation(TranslationOptions):
    fields = ('title', 'description')

class ContactInfoTranslation(TranslationOptions):
    fields = ('address', 'working_hours')

translator.register(Banner, BannerTranslation)
translator.register(AboutCenter, AboutCenterTranslation)
translator.register(ContactInfo, ContactInfoTranslation)
