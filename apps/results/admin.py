from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Result


@admin.register(Result)
class ResultAdmin(TranslationAdmin):
    list_display = ('title', 'result_type', 'year', 'authors', 'laboratory')
    list_filter = ('result_type', 'year', 'laboratory')
    search_fields = ('title', 'authors')
    prepopulated_fields = {'slug': ('title_uz',)}
