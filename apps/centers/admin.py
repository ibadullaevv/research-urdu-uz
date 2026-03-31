from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Center


@admin.register(Center)
class CenterAdmin(TranslationAdmin):
    list_display = ('name', 'founded_year', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    prepopulated_fields = {'slug': ('name_uz',)}
