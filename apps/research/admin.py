from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import ResearchDirection


@admin.register(ResearchDirection)
class ResearchDirectionAdmin(TranslationAdmin):
    list_display = ('name', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    prepopulated_fields = {'slug': ('name_uz',)}
