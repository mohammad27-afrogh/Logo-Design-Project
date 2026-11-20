from modeltranslation.translator import translator, TranslationOptions
from .models import AboutUs, Privacy

class PrivacyTranslationOptions(TranslationOptions):
    fields = ('title', 'discription')

translator.register(Privacy, TranslationOptions=PrivacyTranslationOptions)