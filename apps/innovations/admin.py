from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Innovation


@admin.register(Innovation)
class InnovationAdmin(TranslationAdmin):
    list_display = ('title', 'innovation_type', 'year', 'laboratory')
    list_filter = ('innovation_type', 'year', 'laboratory')
    prepopulated_fields = {'slug': ('title_uz',)}
