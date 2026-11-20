from django.urls import path

from . import views

app_name='page'

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'),
    path('aboutus/', views.about_us_view_page, name='aboutus'),
    path('privacy_vero_design/', views.privacy_page_view, name='privacy'),
]
