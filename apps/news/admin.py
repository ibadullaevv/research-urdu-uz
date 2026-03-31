from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import News


@admin.register(News)
class NewsAdmin(TranslationAdmin):
    list_display = ('title', 'category', 'published_date', 'is_published', 'views')
    list_filter = ('category', 'is_published', 'published_date')
    list_editable = ('is_published',)
    prepopulated_fields = {'slug': ('title_uz',)}
    search_fields = ('title',)
