from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Service


@admin.register(Service)
class ServiceAdmin(TranslationAdmin):
    list_display = ('title', 'laboratory', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    list_filter = ('laboratory',)
    prepopulated_fields = {'slug': ('title_uz',)}
