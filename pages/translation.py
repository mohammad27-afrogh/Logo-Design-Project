from modeltranslation.translator import translator, TranslationOptions
from .models import AboutUs, Privacy

class PrivacyTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

translator.register(Privacy, TranslationOptions=PrivacyTranslationOptions)


class AboutUsTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

translator.register(AboutUs, TranslationOptions=AboutUsTranslationOptions)
