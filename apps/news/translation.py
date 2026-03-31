from modeltranslation.translator import translator, TranslationOptions
from .models import News

class NewsTranslation(TranslationOptions):
    fields = ('title', 'content')

translator.register(News, NewsTranslation)
