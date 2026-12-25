from django.db import models
from django.utils.translation import gettext_lazy as _

from ckeditor.fields import RichTextField

class AboutUs(models.Model):
    title = models.CharField(max_length=100, verbose_name=_("Page Title"))
    slug = models.SlugField(
        unique=True, 
        blank=True, 
        null=False, 
        allow_unicode=True, 
        verbose_name=_("URL Slug")
    )
    
    # تصویر اصلی صفحه (مثلاً عکسی که در بالای صفحه درباره من قرار می‌گیرد)
    hero_image = models.ImageField(
        upload_to='about_us/', 
        blank=True, 
        null=True, 
        verbose_name=_("Hero Image")
    )
    
    # توضیحات اصلی (استفاده از RichTextField برای فرمت‌بندی متن)
    description = RichTextField(verbose_name=_("Main Description"))
    
    # بخشی برای متن کوتاه یا شعار (Slogan) که معمولاً زیر عنوان قرار می‌گیرد
    slogan = models.CharField(
        max_length=255, 
        blank=True, 
        null=True, 
        verbose_name=_("Location (e.g. Tehran, Iran)")
    )

    # برای اینکه بتوانیم صفحه را مدیریت کنیم (مثلاً اگر دو نسخه داشتیم)
    is_active = models.BooleanField(
        default=True, 
        verbose_name=_("Is Active")
    )
    
    # فیلد برای مدیریت زمان تغییرات (بسیار مفید برای سئو و بررسی محتوا)
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_("Last Updated"))

    class Meta:
        verbose_name = "About Us"
        verbose_name_plural = "About Us"

    def __str__(self):
        return self.title


class AboutIconInfo(models.Model):
    """
    Model for the small icon info sections (e.g., Years of Experience, Projects Completed).
    """
    COMMON_ICONS = [
        ('fas fa-award', _('🏆 Award/Achievement')),
        ('fas fa-certificate', _('📜 Certificate')),
        ('fas fa-user-astronaut', _('👨‍🚀 Freelancer')),
        ('fas fa-clock', _('⏰ Time/Experience')),
        ('fas fa-check-circle', _('✅ Completed/Verified')),
        ('fas fa-briefcase', _('💼 Projects/Work')),
        ('fas fa-lightbulb', _('💡 Idea/Creativity')),
        ('fas fa-tools', _('🛠️ Tools/Services')),
        ('fas fa-star', _('⭐ Rating/Star')),
    ]

    title = models.CharField(max_length=100, verbose_name=_("Main Title"))
    subtitle = models.CharField(max_length=100, verbose_name=_("Subtitle"))
    icon_class = models.CharField(
        max_length=50, 
        choices=COMMON_ICONS,
        help_text=_("Select from the list or type a custom FontAwesome class (e.g., 'fas fa-cog')."),
        verbose_name=_("Icon Class")
    )
    order = models.PositiveIntegerField(default=0, verbose_name=_("Display Order"))

    class Meta:
        ordering = ['order']
        verbose_name = "Icon Info"
        verbose_name_plural = "Icon Infos"

    def __str__(self):
        return self.title


class Service(models.Model):
    """
    Model for the 'Our Services' section.
    """
    COMMON_ICONS = [
        ('fas fa-lightbulb', _('💡 Lighting/Lightbulb')),
        ('fas fa-tools', _('🛠️ Installation/Tools')),
        ('fas fa-bolt', _('⚡ Electricity/Power')),
        ('fas fa-home', _('🏠 Home/Construction')),
        ('fas fa-project-diagram', _('📐 Design/Planning')),
        ('fas fa-shield-alt', _('🛡️ Protection/Safety')),
        ('fas fa-cog', _('⚙️ Maintenance/Settings')),
        ('fas fa-truck', _('🚚 Delivery/Logistics')),
    ]

    title = models.CharField(max_length=200, verbose_name=_("Service Title"))
    description = models.TextField(verbose_name=_("Service Description"))
    icon_class = models.CharField(
        max_length=50, 
        choices=COMMON_ICONS,
        help_text=_("Select from the list or type a custom FontAwesome class."),
        verbose_name=_("Icon Class")
    )
    order = models.PositiveIntegerField(default=0, verbose_name=_("Display Order"))

    class Meta:
        ordering = ['order']
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return self.title


class Privacy(models.Model):
    title = models.CharField(_('title privacy'), max_length=100)
    slug = models.SlugField(_('slug'), unique=True, blank=True, null=False, allow_unicode=True)
    description = RichTextField(_('privacy description'))

    class Meta:
        verbose_name = 'privacy'
        verbose_name_plural = 'privacy'

    def __str__(self):
        return self.title


class SocialLink(models.Model):
    """
    Model for social media links (Instagram, LinkedIn, Behance, etc.)
    """
    # لیست شبکه‌های اجتماعی همراه با ایموجی برای دسترسی سریع‌تر و ظاهر بهتر در ادمین
    SOCIAL_ICONS = [
        ('fab fa-instagram', _('📸 Instagram')),
        ('fab fa-linkedin', _('💼 LinkedIn')),
        ('fab fa-behance', _('🎨 Behance')),
        ('fab fa-telegram', _('✈️ Telegram')),
        ('fab fa-whatsapp', _('💬 WhatsApp')),
        ('fab fa-twitter', _('🐦 Twitter/X')),
        ('fab fa-facebook', _('👥 Facebook')),
        ('fab fa-youtube', _('🎬 YouTube')),
        ('fas fa-envelope', _('✉️ Email')),
        ('fas fa-phone', _('📞 Phone')),
    ]

    platform_name = models.CharField(
        max_length=50, 
        verbose_name=_("Platform Name")
    )
    
    url = models.URLField(
        verbose_name=_("Social URL")
    )
    
    icon_class = models.CharField(
        max_length=50, 
        choices=SOCIAL_ICONS,
        default='fab fa-instagram',
        help_text=_("Select the social icon from the list."),
        verbose_name=_("Icon Class")
    )

    class Meta:
        verbose_name = "Social Link"
        verbose_name_plural = "Social Links"
        ordering = ['platform_name']

    def __str__(self):
        return self.platform_name
