from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from .models import AboutUs, Privacy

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
