from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from .models import AboutUs, Privacy, SocialLink

@admin.register(AboutUs)
class AboutUsAdmin(TranslationAdmin):
    list_display = [
        'title',
        'slug',
    ]
    prepopulated_fields = {
        'slug': ['title',]
    }

@admin.register(Privacy)
class PrivacyAdmin(TranslationAdmin):
    list_display = [
        'title',
        'slug',
    ]
    prepopulated_fields = {
        'slug': ['title',]
    }


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = [
        'platform_name',
    ]
