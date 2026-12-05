from modeltranslation.translator import register, TranslationOptions
from .models import AboutUs, Privacy

@register(Privacy)
class PrivacyTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(AboutUs)
class AboutUsTranslationOptions(TranslationOptions):
    fields = ('title', 'description')
