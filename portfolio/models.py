from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

class PortfolioItem(models.Model):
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
        

    title = models.CharField(max_length=200, verbose_name=_("Project Name"))
    slug = models.SlugField(_('slug'), unique=True, blank=True, null=False, allow_unicode=True)
    
    # شباهت با سفارش‌ها (برای فیلترینگ)
    style = models.CharField(max_length=50, choices=STYLE_CHOICES, verbose_name=_("style"))
    personality = models.CharField(max_length=50, choices=PERSONALITY_CHOICES, verbose_name=_("personality"))
    
    # جزئیات مربوط به نمونه کار
    description = models.TextField(verbose_name=_("project description"), blank=True)
    is_featured = models.BooleanField(default=False, verbose_name=_("Display on the home page"))
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)

    def str(self):
        return self.title

    class Meta:
        verbose_name = "portfolio"
        verbose_name_plural = "portfolio"

    def get_absolute_url(self):
        return reverse('portfolio_detail_view', args=[self.slug])

class PortfolioImage(models.Model):
    project = models.ForeignKey(PortfolioItem, on_delete=models.CASCADE, related_name='images', verbose_name=_('PortfolioItem'))
    image = models.ImageField(_('image'), upload_to='portfolio/', blank=True, null=True)

    def __str__(self):
        return f'Image for {self.project.title}'
