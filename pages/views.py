from django.shortcuts import render
from django.views.generic import TemplateView

from .models import AboutUs, AboutIconInfo, Service, SocialLink, Privacy

class HomePageView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['social_links'] = SocialLink.objects.all()

        return context


def about_us_view_page(request):
    # گرفتن اطلاعات از دیتابیس
    about_info = AboutUs.objects.filter(is_active=True).first() # اطلاعات اصلی صفحه درباره من
    icon_infos = AboutIconInfo.objects.all().order_by('order')  # آیکون‌های آماری (مثل 8 سال تجربه)
    services = Service.objects.all().order_by('order')          # لیست خدمات
    social_links = SocialLink.objects.all()                     # لینک‌های شبکه‌های اجتماعی

    context = {
        'about_info': about_info,
        'icon_infos': icon_infos,
        'services': services,
        'social_links': social_links,
    }
    
    return render(request, 'pages/aboutus.html', context)


def privacy_page_view(request):
    privacy = Privacy.objects.first()

    return render(request, 'pages/privacy.html', context={'privacy': privacy})
