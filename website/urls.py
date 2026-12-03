from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path(
        'services/web-and-digital-platforms/',
        views.service_web_digital,
        name='service_web_digital',
    ),
    path(
        'services/app-development/',
        views.service_app_development,
        name='service_app_development',
    ),
    path(
        'services/business-software/',
        views.service_business_software,
        name='service_business_software',
    ),
    path(
        'services/ai-and-automation/',
        views.service_ai_automation,
        name='service_ai_automation',
    ),
    # Legacy service URLs
    path(
        'services/websites-and-web-apps/',
        views.service_web_digital,
        name='service_websites',
    ),
    path(
        'services/software-and-ai-systems/',
        RedirectView.as_view(pattern_name='website:services', permanent=True),
        name='service_software_ai',
    ),
    path(
        'services/brand-and-creative-media/',
        RedirectView.as_view(pattern_name='website:services', permanent=True),
        name='service_brand_creative',
    ),
    path('work/', views.work, name='work'),
    path('work/<slug:slug>/', views.work_detail, name='work_detail'),
    path('journal/', views.journal, name='journal'),
    path('journal/<slug:slug>/', views.journal_detail, name='journal_detail'),
    path('about/', views.about, name='about'),
    path('ventures/', views.ventures, name='ventures'),
    path('ventures/apply/', views.venture_apply, name='venture_apply'),
    path('card/', views.card, name='card'),
    path('card/contact.vcf', views.card_vcard, name='card_vcard'),
    path('contact/', views.contact, name='contact'),
    path('privacy/', views.privacy, name='privacy'),
    path('terms/', views.terms, name='terms'),
    path('robots.txt', views.robots_txt, name='robots'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap'),
    path('api/work/', views.api_work_list, name='api_work'),
    path('api/journal/', views.api_journal_list, name='api_journal'),
    path('api/faqs/', views.api_faq_list, name='api_faq'),
]
