from django.db import models
from django.utils import timezone
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from ckeditor.fields import RichTextField

class Blog(models.Model):
    user = models.ForeignKey(get_user_model(), verbose_name=_('user'), on_delete=models.CASCADE, related_name='user')
    name = models.CharField(_('name'), max_length=200)
    slug = models.SlugField(_('slug'), unique=True, blank=True, null=False, allow_unicode=True)
    view_count = models.IntegerField(_('view count'), default=0)
    cover_blog = models.ImageField(_('cover blog'), upload_to='blog/', blank=True)
    description = RichTextField(_('description'))
    date_time_create = models.DateTimeField(_('date time create'), default=timezone.now)
    date_time_modified = models.DateTimeField(_('date time modified'), auto_now=True)

    class Meta:
        verbose_name_plural = 'Blog'

    def __str__(self):
        return f'{self.name}'

    def get_absolute_url(self):
        return reverse('blog:blog_detail_by_slug', args=[self.slug])
    

class CommentBlog(models.Model):
    blog = models.ForeignKey(Blog, verbose_name=_('blog name'), on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(get_user_model(), verbose_name=_('user'), on_delete=models.CASCADE)
    time_release_comment = models.DateTimeField(_('time release comment'), default=timezone.now)
    body_comment = RichTextField(_('body comment'))
    parent = models.ForeignKey('self', 
                               on_delete=models.CASCADE, 
                               null=True, 
                               blank=True, 
                               related_name='replies', 
                               verbose_name=_('Reply to'),
                            )

    is_approved = models.BooleanField(default=False, verbose_name=_('Approved / View on website'))

    class Meta:
        verbose_name_plural = 'Comment Blog'

    def __str__(self):
        return f'{self.body_comment}'