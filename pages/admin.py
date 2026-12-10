from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from .models import AboutUs, AboutIconInfo, Service, Privacy, SocialLink

@admin.register(AboutUs)
class AboutUsAdmin(TranslationAdmin):
    list_display = [
        'title',
        'is_active',
        'updated_at',
    ]
    prepopulated_fields = {
        'slug': ['title',]
    }

@admin.register(AboutIconInfo)
class AboutIconInfoAdmin(admin.ModelAdmin):
    # نمایش ساده در لیست اصلی
    list_display = ('title', 'order')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    # نمایش ساده در لیست اصلی
    list_display = ('title', 'order')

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
    # نمایش نام پلتفرم و آیکون در لیست اصلی ادمین برای دسترسی سریع
    list_display = [
        'platform_name',
        'icon_class',
        'url',
        ]