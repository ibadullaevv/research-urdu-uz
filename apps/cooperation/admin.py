from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline
from .models import Partner, Memorandum


class MemorandumInline(TranslationTabularInline):
    model = Memorandum
    extra = 1


@admin.register(Partner)
class PartnerAdmin(TranslationAdmin):
    list_display = ('name', 'partner_type', 'country', 'is_active')
    list_filter = ('partner_type', 'is_active')
    prepopulated_fields = {'slug': ('name_uz',)}
    inlines = [MemorandumInline]
