from django import forms
from django.utils.translation import gettext_lazy as _

from phonenumber_field.formfields import PhoneNumberField

from .models import LogoOrder, ReferenceImage
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Field

class AddressFormOrder(forms.Form):
    
    STYLE_CHOICES = [
        ('minimal', _('Minimal and simple')),
        ('typography', _('Typography (text-based)')),
        ('mascot', _('Mascots (Character-based)')),
        ('vintage', _('Classic and vintage')),
        ('modern', _('Modern and geometric')),
        ('abstract', _('Abstract')),
    ]

    PERSONALITY_CHOICES = [
        ('formal', _('Formal and serious')),
        ('playful', _('Happy and playful')),
        ('luxury', _('Luxurious and Exclusive')),
        ('affordable', _('Economic and General')),
        ('bold', _('Bold and powerful')),
        ('elegant', _('Elegant and dignified')),
    ]

    CURRENCY_CHOICES = [
        ('IRT', _('Toman (تومان)')),
        ('USD', _('US Dollar ($)')),
    ]

    name = forms.CharField(label=_('name'), required=True, max_length=120, help_text=_('The brand name to be included in the design'))
    phone_number = PhoneNumberField(
        label=_('phone number'), 
        required=True,
        help_text=_('Enter phone number with country code (e.g., +989123456789)')
    )
    style = forms.ChoiceField(label=_('style'), required=True, choices=[('', _("The visual style of the logo..."))] + STYLE_CHOICES)
    personality = forms.ChoiceField(label=_('personality'), required=True, choices=[('', _("The brand personality..."))] + PERSONALITY_CHOICES)
    color_preferences = forms.CharField(label=_('color preferences'), required=True, max_length=200, help_text=_('Preferred colors (e.g., black and gold).'))
    usage = forms.CharField(label=_('usage'), required=True, max_length=200, help_text=_('Target usage (e.g., website, business card, etc.).'))
    
    brief_text = forms.CharField(label=_('brief text'), required=True, widget=forms.Textarea(attrs={'rows': 4}), help_text=_('Detailed description.')) 
    
    # واحد پول و بودجه
    currency = forms.ChoiceField(label=_('currency'), required=True, choices=CURRENCY_CHOICES, initial='USD')
    budget = forms.DecimalField(label=_('budget'), required=True, max_digits=12, decimal_places=0, help_text=_('Your estimated budget.'))

    deadline = forms.DateField(label=_('deadline'), required=True, widget=forms.DateInput(attrs={'type': 'date'}), help_text=_('Expected delivery date.'))

    reference_image_file = forms.ImageField(label=_('reference image file'), required=False, help_text=_('Upload a reference image or sketch.'))
    reference_url_link = forms.URLField(label=_('reference url link'), required=False, help_text=_('Provide a URL link (e.g., Pinterest).'))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_class = 'order-form needs-validation'
        self.helper.attrs = {'enctype': 'multipart/form-data'}
        
        # چیدمان حرفه‌ای فیلدها با Crispy Layout
        self.helper.layout = Layout(
            'name',
            'phone_number',
            'style',
            'personality',
            'color_preferences',
            'usage',
            'brief_text',
            # قرار دادن بودجه و واحد پول کنار هم در یک سطر
            Row(
                Column('budget', css_class='form-group col-md-8 mb-3'),
                Column('currency', css_class='form-group col-md-4 mb-3'),
                css_class='form-row'
            ),
            'deadline',
            'reference_image_file',
            'reference_url_link',
        )

    def save(self, commit=True):
        cleaned_data = self.cleaned_data
        ref_image = cleaned_data.pop('reference_image_file', None)
        ref_url = cleaned_data.pop('reference_url_link', None)
        phone_number = cleaned_data.pop('phone_number', None)

        order = LogoOrder.objects.create(**cleaned_data, phone_number=phone_number)

        if ref_image or ref_url:
            new_ref = ReferenceImage.objects.create(
                image=ref_image if ref_image else None,
                url=ref_url if ref_url else ''
            )
            order.references.add(new_ref)

        if commit:
            order.save()

        return order


class ReferenceImageForms(forms.ModelForm):
    class Meta:
        model = ReferenceImage
        fields = [
            'image',
            'url',
        ]
