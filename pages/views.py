from django.shortcuts import render
from django.views.generic import TemplateView

from .models import AboutUs, Privacy, SocialLink

class HomePageView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['social_links'] = SocialLink.objects.all()

        return context


def about_us_view_page(request):
    about_us = AboutUs.objects.first()

    return render(request, 'pages/aboutus.html', context={'about_us': about_us})


def privacy_page_view(request):
    privacy = Privacy.objects.first()

    return render(request, 'pages/privacy.html', context={'privacy': privacy})
