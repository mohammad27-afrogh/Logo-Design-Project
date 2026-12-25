"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf.urls.static import static
from django.conf import settings
from django.conf.urls.i18n import i18n_patterns # این را حتما اضافه کنید

urlpatterns = [
    path('admin/', admin.site.urls),
    # این بخش‌ها خارج از i18n_patterns هستند تا همیشه ثابت بمانند
    path('accounts/', include('accounts.urls')),
]

# تمام بخش‌هایی که نیاز به ترجمه دارند (هم متن‌های کد و هم مدل‌ها) را اینجا می‌گذاریم
urlpatterns += i18n_patterns(
    path('', include('pages.urls')),
    path('orders/', include('orders.urls')),
    path('portfolio/', include('portfolio.urls')),
    path('blogs/', include('blogs.urls')),
    prefix_default_language=False # این باعث می‌شود زبان پیش‌فرض در URL نمایش داده شود
)

# اضافه کردن مسیر Rosetta و فایل‌های Media
if 'rosetta' in settings.INSTALLED_APPS:
    urlpatterns += [
        re_path(r'^rosetta/', include('rosetta.urls'))
    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
