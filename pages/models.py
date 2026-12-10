from django.db import models

from ckeditor.fields import RichTextField

class AboutUs(models.Model):
    title = models.CharField(max_length=100, verbose_name="Page Title")
    slug = models.SlugField(
        unique=True, 
        blank=True, 
        null=False, 
        allow_unicode=True, 
        verbose_name="URL Slug"
    )
    
    # تصویر اصلی صفحه (مثلاً عکسی که در بالای صفحه درباره من قرار می‌گیرد)
    hero_image = models.ImageField(
        upload_to='about_us/', 
        blank=True, 
        null=True, 
        verbose_name="Hero Image"
    )
    
    # توضیحات اصلی (استفاده از RichTextField برای فرمت‌بندی متن)
    description = RichTextField(verbose_name="Main Description")
    
    # بخشی برای متن کوتاه یا شعار (Slogan) که معمولاً زیر عنوان قرار می‌گیرد
    slogan = models.CharField(
        max_length=255, 
        blank=True, 
        null=True, 
        verbose_name="Slogan/Short Text"
    )

    # برای اینکه بتوانیم صفحه را مدیریت کنیم (مثلاً اگر دو نسخه داشتیم)
    is_active = models.BooleanField(
        default=True, 
        verbose_name="Is Active"
    )
    
    # فیلد برای مدیریت زمان تغییرات (بسیار مفید برای سئو و بررسی محتوا)
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")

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
        ('fas fa-award', '🏆 Award/Achievement'),
        ('fas fa-certificate', '📜 Certificate'),
        ('fas fa-user-astronaut', '👨‍🚀 Freelancer'),
        ('fas fa-clock', '⏰ Time/Experience'),
        ('fas fa-check-circle', '✅ Completed/Verified'),
        ('fas fa-briefcase', '💼 Projects/Work'),
        ('fas fa-lightbulb', '💡 Idea/Creativity'),
        ('fas fa-tools', '🛠️ Tools/Services'),
        ('fas fa-star', '⭐ Rating/Star'),
    ]

    title = models.CharField(max_length=100, verbose_name="Main Title")
    subtitle = models.CharField(max_length=100, verbose_name="Subtitle")
    icon_class = models.CharField(
        max_length=50, 
        choices=COMMON_ICONS,
        help_text="Select from the list or type a custom FontAwesome class (e.g., 'fas fa-cog').",
        verbose_name="Icon Class"
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Display Order")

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
        ('fas fa-lightbulb', '💡 Lighting/Lightbulb'),
        ('fas fa-tools', '🛠️ Installation/Tools'),
        ('fas fa-bolt', '⚡ Electricity/Power'),
        ('fas fa-home', '🏠 Home/Construction'),
        ('fas fa-project-diagram', '📐 Design/Planning'),
        ('fas fa-shield-alt', '🛡️ Protection/Safety'),
        ('fas fa-cog', '⚙️ Maintenance/Settings'),
        ('fas fa-truck', '🚚 Delivery/Logistics'),
    ]

    title = models.CharField(max_length=200, verbose_name="Service Title")
    description = models.TextField(verbose_name="Service Description")
    icon_class = models.CharField(
        max_length=50, 
        choices=COMMON_ICONS,
        help_text="Select from the list or type a custom FontAwesome class.",
        verbose_name="Icon Class"
    )
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Service Image (Optional)")
    order = models.PositiveIntegerField(default=0, verbose_name="Display Order")

    class Meta:
        ordering = ['order']
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return self.title


class Privacy(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=False, allow_unicode=True)
    description = RichTextField()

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
        ('fab fa-instagram', '📸 Instagram'),
        ('fab fa-linkedin', '💼 LinkedIn'),
        ('fab fa-behance', '🎨 Behance'),
        ('fab fa-telegram', '✈️ Telegram'),
        ('fab fa-whatsapp', '💬 WhatsApp'),
        ('fab fa-twitter', '🐦 Twitter/X'),
        ('fab fa-facebook', '👥 Facebook'),
        ('fab fa-youtube', '🎬 YouTube'),
        ('fas fa-envelope', '✉️ Email'),
        ('fas fa-phone', '📞 Phone'),
    ]

    platform_name = models.CharField(
        max_length=50, 
        verbose_name="Platform Name"
    )
    
    url = models.URLField(
        verbose_name="Social URL"
    )
    
    icon_class = models.CharField(
        max_length=50, 
        choices=SOCIAL_ICONS,
        default='fab fa-instagram',
        help_text="Select the social icon from the list.",
        verbose_name="Icon Class"
    )

    class Meta:
        verbose_name = "Social Link"
        verbose_name_plural = "Social Links"
        ordering = ['platform_name']

    def __str__(self):
        return self.platform_name
