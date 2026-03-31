from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Banner, AboutCenter, ContactInfo, ContactMessage


@admin.register(Banner)
class BannerAdmin(TranslationAdmin):
    list_display = ('title', 'is_active', 'order')
    list_editable = ('is_active', 'order')


@admin.register(AboutCenter)
class AboutCenterAdmin(TranslationAdmin):
    list_display = ('title',)


@admin.register(ContactInfo)
class ContactInfoAdmin(TranslationAdmin):
    list_display = ('email', 'phone')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    list_editable = ('is_read',)
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
