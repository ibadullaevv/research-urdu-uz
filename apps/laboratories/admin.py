from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline
from .models import Laboratory, Equipment, Staff


class EquipmentInline(TranslationTabularInline):
    model = Equipment
    extra = 1


class StaffInline(TranslationTabularInline):
    model = Staff
    extra = 1


@admin.register(Laboratory)
class LaboratoryAdmin(TranslationAdmin):
    list_display = ('name', 'center', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    list_filter = ('center', 'directions')
    prepopulated_fields = {'slug': ('name_uz',)}
    filter_horizontal = ('directions',)
    inlines = [EquipmentInline, StaffInline]
