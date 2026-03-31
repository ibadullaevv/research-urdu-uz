from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Project


@admin.register(Project)
class ProjectAdmin(TranslationAdmin):
    list_display = ('title', 'project_type', 'status', 'start_year', 'laboratory')
    list_filter = ('project_type', 'status', 'start_year', 'laboratory', 'direction')
    prepopulated_fields = {'slug': ('title_uz',)}
