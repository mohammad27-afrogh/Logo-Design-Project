from django import forms

from .models import AboutUs, AboutIconInfo, Service, SocialLink, Privacy

class AboutUsForm(forms.ModelForm):
    class Meta:
        model = AboutUs
        fields = ['title', 'slug', 'hero_image', 'slogan', 'description', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter page title...'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter slug...'}),
            'slogan': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter a short slogan...'}),
            # فیلد description به صورت خودکار با CKEditor (اگر در مدل تنظیم شده باشد) رندر می‌شود
        }


class AboutIconInfoForm(forms.ModelForm):
    class Meta:
        model = AboutIconInfo
        fields = ['title', 'subtitle', 'icon_class', 'order']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'subtitle': forms.TextInput(attrs={'class': 'form-control'}),
            'icon_class': forms.Select(attrs={'class': 'form-control'}), # برای اینکه به صورت منوی کشویی با ایموجی‌ها نمایش داده شود
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'description', 'icon_class', 'image', 'order']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'icon_class': forms.Select(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class SocialLinkForm(forms.ModelForm):
    class Meta:
        model = SocialLink
        fields = ['platform_name', 'url', 'icon_class']
        widgets = {
            'platform_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. My Instagram'}),
            'url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'icon_class': forms.Select(attrs={'class': 'form-control'}),
        }


class PrivacyForms(forms.ModelForm):
    class Meta:
        model = Privacy
        fields = [
            'title',
            'description',
        ]
