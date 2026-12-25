from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from phonenumber_field.modelfields import PhoneNumberField

class ReferenceImage(models.Model):
    # این مدل را حتما باید داشته باشی تا ManyToMany کار کند
    image = models.ImageField(_('image'), upload_to='references/')
    url = models.URLField(_('url'), blank=True, null=True, help_text=_('Link to Pinterest or other sources'))

    def str(self):
        return f"Reference {self.id}"

class LogoOrder(models.Model):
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
    
    STATUS_CHOICES = [
        ('pending', _('Pending review')),
        ('confirmed', _('Confirmed & Approved')),
        ('designing', _('In Progress (Designing)')),
        ('revision', _('Under Revision')),
        ('completed', _('Completed & Delivered')),
        ('cancelled', _('Cancelled')),
    ]

    CURRENCY_CHOICES = [
        ('IRT', _('Toman')),
        ('USD', _('USD ($)')),
    ]

    # --- User & Basic Info ---
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name=_('user'),  null=True, blank=True, on_delete=models.SET_NULL, related_name='logo_orders')
    name = models.CharField(_('name'), max_length=120, help_text=_('The brand name to be included in the design'))
    slug = models.SlugField(_('slug'), unique=True, blank=True, null=False, allow_unicode=True)

    # --- Design Details ---
    style = models.CharField(_('style'), max_length=20, choices=STYLE_CHOICES, help_text=_('The visual style of the logo.'))
    personality = models.CharField(_('personality'), max_length=20, choices=PERSONALITY_CHOICES, help_text=_('The brand personality (e.g., formal, playful, or luxury).'))
    color_preferences = models.CharField(_('color preferences'), max_length=200, help_text=_('Preferred colors (e.g., black and gold).'))
    usage = models.CharField(_('usage'), max_length=200, help_text=_('Target usage (e.g., website, business card, etc.).'))

    # --- Project Scope ---
    brief_text = models.TextField(_('brief text'), help_text=_('Detailed description of the brand and requirements.')) 
    budget = models.DecimalField(_('budget'), max_digits=12, decimal_places=0, help_text=_('Budget in Toman (e.g., 5000000).'))
    currency = models.CharField(_('currency'), max_length=3, choices=CURRENCY_CHOICES, default='USD')
    deadline = models.DateField(_('deadline'), help_text=_('Expected delivery date.'))
    phone_number = PhoneNumberField(
        _('phone number'), 
        region=None,  # اگر None باشد، کاربر باید کد کشور را وارد کند (مثل +98 یا +1)
        null=False,   # اضافه شد: اجازه نمی‌دهد در دیتابیس خالی بماند
        blank=False,  # اضافه شد: اجازه نمی‌دهد در فرم هم خالی بماند
        help_text=_('Enter phone number with country code (e.g., +989123456789)')
    )

    # --- Assets ---
    references = models.ManyToManyField(ReferenceImage, _('references'), help_text=_('Upload reference images or provide links.'))

    # --- Admin & Management ---
    status = models.CharField(_('status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_notes = models.TextField(_('admin notes'), blank=True, help_text=_('Internal notes for admin use only.'))
    final_file = models.FileField(_('final file'), upload_to='deliveries/', null=True, blank=True, help_text=_('The final high-resolution design files.'))

    # --- Metadata ---
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    def str(self):
        return f"Order {self.name}"
