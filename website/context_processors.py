from pathlib import Path

from django.conf import settings

from . import catalog


def _asset_version(*relative_paths: str) -> str:
    """Cache-bust token from the newest of the given static files."""
    newest = 0
    root = Path(settings.BASE_DIR) / 'static'
    for relative in relative_paths:
        path = root / relative
        if path.is_file():
            newest = max(newest, int(path.stat().st_mtime))
    return str(newest or 1)


def _menu_feature_project(request):
    """Pick a featured project that changes by section/path."""
    projects = [project for project in catalog.get_featured_projects() if project]
    if not projects:
        return None
    seed = (request.path or '/').strip('/') or 'home'
    index = sum(ord(ch) for ch in seed) % len(projects)
    return projects[index]


def site_settings(request):
    whatsapp = (settings.SITE_WHATSAPP or '').strip()
    whatsapp_digits = ''.join(ch for ch in whatsapp if ch.isdigit())
    whatsapp_url = f'https://wa.me/{whatsapp_digits}' if whatsapp_digits else ''

    phone = (getattr(settings, 'SITE_PHONE', '') or '').strip()
    phone_digits = ''.join(ch for ch in phone if ch.isdigit())
    if not phone_digits:
        phone_digits = whatsapp_digits
    phone_tel = f'tel:+{phone_digits}' if phone_digits else ''

    menu_feature_project = None
    nav_services = []
    try:
        menu_feature_project = _menu_feature_project(request)
        nav_services = [
            {
                'label': item['title'],
                'name': item['url_name'].split(':')[-1],
                'url_name': item['url_name'],
            }
            for item in catalog.get_service_verticals()
        ]
    except Exception:
        # Keep the public site usable if catalog/DB lookups fail.
        pass

    return {
        'SITE_NAME': settings.SITE_NAME,
        'SITE_EMAIL': settings.SITE_EMAIL,
        'SITE_WHATSAPP': whatsapp,
        'SITE_WHATSAPP_URL': whatsapp_url,
        'SITE_PHONE': phone or whatsapp,
        'SITE_PHONE_TEL': phone_tel,
        'SITE_LOCATION': settings.SITE_LOCATION,
        'SITE_URL': settings.SITE_URL,
        'SITE_INSTAGRAM_URL': settings.SITE_INSTAGRAM_URL,
        'SITE_TIKTOK_URL': settings.SITE_TIKTOK_URL,
        'SITE_LINKEDIN_URL': settings.SITE_LINKEDIN_URL,
        'STATIC_ASSET_VERSION': _asset_version('css/main.css', 'js/site.js'),
        'menu_feature_project': menu_feature_project,
        'NAV_SERVICES': nav_services,
    }
