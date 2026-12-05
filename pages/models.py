from django.db import models

from ckeditor.fields import RichTextField

class AboutUs(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=False, allow_unicode=True)
    description = RichTextField()

    class Meta:
        verbose_name = 'aboutus'
        verbose_name_plural = 'aboutus'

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
    platform_name = models.CharField(max_length=50)        
    url = models.URLField()
    icon_class = models.CharField(max_length=50)

    def __str__(self):
        return self.platform_name
