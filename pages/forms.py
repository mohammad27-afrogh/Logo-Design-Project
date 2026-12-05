from django import forms

from .models import AboutUs, Privacy, SocialLink

class AboutUsForms(forms.ModelForm):
    class Meta:
        model = AboutUs
        fields = [
            'title',
            'description',
        ]


class PrivacyForms(forms.ModelForm):
    class Meta:
        model = Privacy
        fields = [
            'title',
            'description',
        ]


class SocialLinkForms(forms.ModelForm):
    class Meta:
        model = SocialLink
        fields = [
            'platform_name',
            'url',
            'icon_class',
        ]