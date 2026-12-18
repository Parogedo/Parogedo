import random
from urllib.parse import quote

from django.conf import settings
from django.contrib import messages
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.templatetags.static import static
from django.urls import reverse
from django.views.decorators.http import require_GET

from . import catalog
from .forms import ProjectBriefForm, QuickMessageForm, VentureApplicationForm

_AUTOMATION_SLUGS = {
    'academy-lead-router',
    'hotel-guest-concierge',
    'support-ticket-triage',
    'farm-coop-payments',
}


def _page_int(value, default=1):
    try:
        return max(int(value), 1)
    except (TypeError, ValueError):
        return default


def _asset(value):
    if not value:
        return ''
    text = str(value).strip()
    if text.startswith(('http://', 'https://', '/media/', '/static/')):
        return text
    return static(text)


def projects_for_vertical(url_name):
    """Case studies that belong to a service vertical."""
    if url_name == 'website:service_web_digital':
        return catalog.get_projects(category_id='web')
    if url_name == 'website:service_app_development':
        return catalog.get_projects(category_id='apps')
    if url_name == 'website:service_business_software':
        return catalog.get_projects(category_id='software')
    if url_name == 'website:service_ai_automation':
        projects = catalog.get_projects(category_id='automation')
        if projects:
            return projects
        return [
            project
            for project in catalog.get_projects()
            if project.get('slug') in _AUTOMATION_SLUGS
        ]
    return []


def session_feature_project(request, url_name):
    """Pick one related project per vertical and keep it for the browser session."""
    candidates = projects_for_vertical(url_name)
    if not candidates:
        return None

    session_map = request.session.get('services_hub_projects') or {}
    slug = session_map.get(url_name)
    project = next((item for item in candidates if item.get('slug') == slug), None)
    if project is None:
        project = random.choice(candidates)
        session_map[url_name] = project['slug']
        request.session['services_hub_projects'] = session_map
    return project


def _ordered_projects():
    featured = catalog.get_featured_projects()
    featured_slugs = {project['slug'] for project in featured}
    rest = [
        project
        for project in catalog.get_projects()
        if project['slug'] not in featured_slugs
    ]
    return list(featured) + rest


def _filter_projects(category='all'):
    projects = _ordered_projects()
    if category in {'', 'all', None}:
        return projects
    if category == 'venture':
        return [project for project in projects if project.get('venture')]
    return [
        project
        for project in projects
        if project.get('category_id') == category
    ]


def _testimonial_entries():
    testimonials = []
    for item in catalog.get_testimonials():
        entry = dict(item)
        project = (
            catalog.get_project(item.get('project_slug', ''))
            if item.get('project_slug')
            else None
        )
        entry['project'] = project
        avatar = (item.get('avatar') or '').strip()
        if avatar:
            entry['avatar_url'] = _asset(avatar)
        else:
            seed = quote(item.get('name') or item.get('initials') or 'parogedo', safe='')
            entry['avatar_url'] = (
                f'https://api.dicebear.com/11.x/dylan/svg?seed={seed}'
            )
        testimonials.append(entry)
    return testimonials


def home(request):
    return render(
        request,
        'website/home.html',
        {
            'service_verticals': catalog.get_service_verticals(),
            'featured_work': catalog.get_featured_projects(),
            'client_logos': catalog.get_clients(),
            'lifecycle_steps': catalog.get_lifecycle_steps(),
            'testimonials': _testimonial_entries(),
            'faqs': catalog.paginate(
                catalog.get_faqs('site'),
                page=1,
                page_size=catalog.PAGE_SIZE_FAQ,
            ),
        },
    )


def services(request):
    service_verticals = []
    for item in catalog.get_service_verticals():
        entry = dict(item)
        detail = catalog.get_service_detail(item['url_name']) or {}
        entry['offerings'] = [
            offering.get('title')
            for offering in detail.get('offerings', [])
            if offering.get('title')
        ]
        entry['feature_project'] = session_feature_project(request, item['url_name'])
        service_verticals.append(entry)

    return render(
        request,
        'website/services.html',
        {
            'service_verticals': service_verticals,
            'retainers': catalog.get_retainers(),
        },
    )


def _service_page(request, url_name, template_name):
    service = catalog.get_service_detail(url_name)
    if service is None:
        raise Http404()
    projects = projects_for_vertical(url_name)[:4]
    sibling_services = [
        item
        for item in catalog.get_service_verticals()
        if item['url_name'] != url_name
    ]
    return render(
        request,
        template_name,
        {
            'service': service,
            'projects': projects,
            'sibling_services': sibling_services,
        },
    )


def service_web_digital(request):
    return _service_page(
        request,
        'website:service_web_digital',
        'website/services_web_digital.html',
    )


def service_app_development(request):
    return _service_page(
        request,
        'website:service_app_development',
        'website/services_app_development.html',
    )


def service_business_software(request):
    return _service_page(
        request,
        'website:service_business_software',
        'website/services_business_software.html',
    )


def service_ai_automation(request):
    return _service_page(
        request,
        'website:service_ai_automation',
        'website/services_ai_automation.html',
    )


def work(request):
    category = (request.GET.get('category') or 'all').strip() or 'all'
    page = _page_int(request.GET.get('page'), 1)
    filtered = _filter_projects(category)
    page_data = catalog.paginate(
        filtered,
        page=page,
        page_size=catalog.PAGE_SIZE_WORK,
    )
    return render(
        request,
        'website/work.html',
        {
            'projects': page_data['items'],
            'work_filters': catalog.get_work_filters(),
            'active_category': category,
            'page_data': page_data,
            'total_count': page_data['total'],
        },
    )


def work_detail(request, slug):
    study = catalog.get_project(slug)
    if study is None:
        raise Http404()
    return render(
        request,
        'website/work_detail.html',
        {
            'study': study,
            'related_projects': catalog.get_related_projects(slug, limit=2),
        },
    )


def about(request):
    return render(
        request,
        'website/about.html',
        {
            'about': catalog.get_about(),
            'service_verticals': catalog.get_service_verticals(),
        },
    )


def card(request):
    """NFC / business-card landing page — not linked from main site nav."""
    return render(
        request,
        'website/card.html',
        {
            'about': catalog.get_about(),
            'services': catalog.get_service_verticals(),
            'projects': catalog.get_featured_projects()[:3],
        },
    )


def card_vcard(request):
    """vCard for Save Contact — served inline so phones can open Add Contact."""
    about = catalog.get_about()
    founder = about.get('founder') or {}
    whatsapp = (settings.SITE_WHATSAPP or '').strip()
    phone = (getattr(settings, 'SITE_PHONE', '') or whatsapp or '').strip()
    phone_digits = ''.join(ch for ch in phone if ch.isdigit())
    email = (settings.SITE_EMAIL or '').strip()
    org = (settings.SITE_NAME or 'PAROGEDO.').strip()
    location = (settings.SITE_LOCATION or 'Nairobi, Kenya').strip()
    site_url = (settings.SITE_URL or '').rstrip('/')

    name_parts = (founder.get('name') or '').split()
    family = name_parts[-1] if name_parts else ''
    given = (
        ' '.join(name_parts[:-1])
        if len(name_parts) > 1
        else (name_parts[0] if name_parts else '')
    )

    lines = [
        'BEGIN:VCARD',
        'VERSION:3.0',
        f'N:{family};{given};;;',
        f"FN:{founder.get('name', '')}",
        f'ORG:{org}',
        f"TITLE:{founder.get('role', '')}",
    ]
    if phone_digits:
        lines.append(f'TEL;TYPE=CELL:+{phone_digits}')
    if email:
        lines.append(f'EMAIL;TYPE=INTERNET:{email}')
    if site_url:
        lines.append(f'URL:{site_url}')
    if location:
        lines.append(f'ADR;TYPE=WORK:;;{location};;;;')
    lines.append('END:VCARD')

    ua = request.META.get('HTTP_USER_AGENT', '').lower()
    if 'android' in ua:
        content_type = 'text/x-vcard; charset=utf-8'
    else:
        content_type = 'text/vcard; charset=utf-8'

    body = '\r\n'.join(lines) + '\r\n'
    response = HttpResponse(body, content_type=content_type)
    response['Content-Disposition'] = 'inline; filename="parogedo-james-mule.vcf"'
    response['Content-Length'] = str(len(body.encode('utf-8')))
    return response


def journal(request):
    category = (request.GET.get('category') or 'all').strip() or 'all'
    page = _page_int(request.GET.get('page'), 1)
    posts = catalog.get_journal_posts(
        category_id=None if category == 'all' else category
    )
    page_data = catalog.paginate(
        posts,
        page=page,
        page_size=catalog.PAGE_SIZE_JOURNAL,
    )
    return render(
        request,
        'website/journal.html',
        {
            'posts': page_data['items'],
            'journal_filters': catalog.get_journal_filters(),
            'active_category': category,
            'page_data': page_data,
            'total_count': page_data['total'],
        },
    )


def journal_detail(request, slug):
    post = catalog.get_journal_post(slug)
    if post is None:
        raise Http404()
    return render(
        request,
        'website/journal_detail.html',
        {
            'post': post,
            'related_posts': catalog.get_related_journal_posts(slug, limit=3),
        },
    )


def ventures(request):
    projects = catalog.get_projects(venture=True)[:4]
    venture = catalog.get_venture()
    faq_page = catalog.paginate(
        venture.get('faqs') or [],
        page=1,
        page_size=catalog.PAGE_SIZE_FAQ,
    )
    return render(
        request,
        'website/ventures.html',
        {
            'venture': venture,
            'projects': projects,
            'venture_faqs': faq_page,
        },
    )


def _wants_json(request):
    requested = (request.headers.get('X-Requested-With') or '').lower()
    accept = request.headers.get('Accept') or ''
    return requested == 'xmlhttprequest' or 'application/json' in accept


def _form_error_message(form):
    if form.non_field_errors():
        return form.non_field_errors()[0]
    for field in form:
        if field.errors:
            return field.errors[0]
    return 'Please check the form and try again.'


def _form_error_payload(form):
    errors = {}
    if form.non_field_errors():
        errors['__all__'] = form.non_field_errors()[0]
    for field in form:
        if field.errors:
            errors[field.html_name] = field.errors[0]
    return {
        'ok': False,
        'error': _form_error_message(form),
        'errors': errors,
    }


def venture_apply(request):
    venture = catalog.get_venture()
    form = VentureApplicationForm()
    wants_json = _wants_json(request)
    if request.method == 'POST':
        form = VentureApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                form.save()
            except Exception:
                error = 'We could not submit your application just now. Please try again in a moment.'
                if wants_json:
                    return JsonResponse({'ok': False, 'error': error}, status=500)
                messages.error(request, error)
            else:
                success = (
                    'Application received. We review selectively and reply within '
                    f'{venture.get("reply_sla", "5–7 business days")}.'
                )
                if wants_json:
                    return JsonResponse({'ok': True, 'message': success})
                messages.success(request, success)
                return redirect('website:venture_apply')
        elif wants_json:
            return JsonResponse(_form_error_payload(form), status=400)
    return render(
        request,
        'website/ventures_apply.html',
        {
            'venture': venture,
            'form': form,
        },
    )


def contact(request):
    active_mode = request.POST.get('intake_mode') or request.GET.get('mode') or 'brief'
    if active_mode not in {'quick', 'brief'}:
        active_mode = 'brief'

    quick_form = QuickMessageForm(prefix='quick')
    brief_form = ProjectBriefForm(prefix='brief')
    wants_json = _wants_json(request)

    if request.method == 'POST':
        if active_mode == 'quick':
            quick_form = QuickMessageForm(request.POST, prefix='quick')
            if quick_form.is_valid():
                try:
                    quick_form.save()
                except Exception:
                    error = 'We could not send your message just now. Please try again in a moment.'
                    if wants_json:
                        return JsonResponse({'ok': False, 'error': error}, status=500)
                    messages.error(request, error)
                else:
                    success = 'Message received. We review all briefs within 24 business hours.'
                    if wants_json:
                        return JsonResponse({'ok': True, 'message': success})
                    messages.success(request, success)
                    return redirect('website:contact')
            elif wants_json:
                return JsonResponse(_form_error_payload(quick_form), status=400)
        else:
            brief_form = ProjectBriefForm(request.POST, prefix='brief')
            if brief_form.is_valid():
                try:
                    brief_form.save()
                except Exception:
                    error = 'We could not send your brief just now. Please try again in a moment.'
                    if wants_json:
                        return JsonResponse({'ok': False, 'error': error}, status=500)
                    messages.error(request, error)
                else:
                    success = (
                        'Project brief received. We will respond within 24 business hours '
                        'with an initial technical assessment.'
                    )
                    if wants_json:
                        return JsonResponse({'ok': True, 'message': success})
                    messages.success(request, success)
                    return redirect('website:contact')
            elif wants_json:
                return JsonResponse(_form_error_payload(brief_form), status=400)
            active_mode = 'brief'

    return render(
        request,
        'website/contact.html',
        {
            'active_mode': active_mode,
            'quick_form': quick_form,
            'brief_form': brief_form,
            'faqs': catalog.paginate(
                catalog.get_faqs('site'),
                page=1,
                page_size=catalog.PAGE_SIZE_FAQ,
            ),
        },
    )


def privacy(request):
    return render(request, 'website/privacy.html')


def terms(request):
    return render(request, 'website/terms.html')


def robots_txt(request):
    sitemap_url = request.build_absolute_uri(reverse('website:sitemap'))
    lines = [
        'User-agent: *',
        'Allow: /',
        'Disallow: /admin/',
        'Disallow: /card/',
        'Disallow: /api/',
        f'Sitemap: {sitemap_url}',
        '',
    ]
    return HttpResponse('\n'.join(lines), content_type='text/plain')


def sitemap_xml(request):
    from django.utils import timezone

    today = timezone.now().date().isoformat()
    entries = [
        (reverse('website:home'), '1.0', 'weekly', today),
        (reverse('website:services'), '0.9', 'weekly', today),
        (reverse('website:service_web_digital'), '0.8', 'monthly', today),
        (reverse('website:service_app_development'), '0.8', 'monthly', today),
        (reverse('website:service_business_software'), '0.8', 'monthly', today),
        (reverse('website:service_ai_automation'), '0.8', 'monthly', today),
        (reverse('website:work'), '0.9', 'weekly', today),
        (reverse('website:journal'), '0.9', 'weekly', today),
        (reverse('website:about'), '0.7', 'monthly', today),
        (reverse('website:ventures'), '0.8', 'monthly', today),
        (reverse('website:venture_apply'), '0.6', 'monthly', today),
        (reverse('website:contact'), '0.8', 'monthly', today),
        (reverse('website:privacy'), '0.3', 'yearly', today),
        (reverse('website:terms'), '0.3', 'yearly', today),
    ]
    for project in catalog.get_projects():
        entries.append(
            (
                reverse('website:work_detail', kwargs={'slug': project['slug']}),
                '0.7',
                'monthly',
                today,
            )
        )
    for post in catalog.get_journal_posts():
        post_date = post.get('date')
        if hasattr(post_date, 'isoformat'):
            lastmod = post_date.isoformat()
        else:
            lastmod = str(post_date or today)
        entries.append(
            (
                reverse('website:journal_detail', kwargs={'slug': post['slug']}),
                '0.7',
                'monthly',
                lastmod,
            )
        )

    urls = '\n'.join(
        (
            '  <url>\n'
            f'    <loc>{request.build_absolute_uri(path)}</loc>\n'
            f'    <lastmod>{lastmod}</lastmod>\n'
            f'    <changefreq>{changefreq}</changefreq>\n'
            f'    <priority>{priority}</priority>\n'
            '  </url>'
        )
        for path, priority, changefreq, lastmod in entries
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'{urls}\n'
        '</urlset>\n'
    )
    return HttpResponse(xml, content_type='application/xml')


def _json_error(message, status=400):
    return JsonResponse(
        {
            'ok': False,
            'error': message,
            'items_html': '',
            'has_next': False,
        },
        status=status,
    )


@require_GET
def api_work_list(request):
    category = (request.GET.get('category') or 'all').strip() or 'all'
    page = _page_int(request.GET.get('page'), 1)
    try:
        filtered = _filter_projects(category)
        page_data = catalog.paginate(
            filtered,
            page=page,
            page_size=catalog.PAGE_SIZE_WORK,
        )
        start_index = (page_data['page'] - 1) * page_data['page_size']
        html = render_to_string(
            'website/partials/work_cards.html',
            {
                'projects': page_data['items'],
                'start_index': start_index,
            },
            request=request,
        )
        return JsonResponse(
            {
                'ok': True,
                'page': page_data['page'],
                'total': page_data['total'],
                'has_next': page_data['has_next'],
                'next_page': page_data['page'] + 1 if page_data['has_next'] else None,
                'items_html': html,
                'count': len(page_data['items']),
            }
        )
    except Exception:
        return _json_error('We could not load more projects right now. Please try again.', 500)


@require_GET
def api_journal_list(request):
    category = (request.GET.get('category') or 'all').strip() or 'all'
    page = _page_int(request.GET.get('page'), 1)
    try:
        posts = catalog.get_journal_posts(
            category_id=None if category == 'all' else category
        )
        page_data = catalog.paginate(
            posts,
            page=page,
            page_size=catalog.PAGE_SIZE_JOURNAL,
        )
        start_index = (page_data['page'] - 1) * page_data['page_size']
        html = render_to_string(
            'website/partials/journal_cards.html',
            {
                'posts': page_data['items'],
                'start_index': start_index,
            },
            request=request,
        )
        return JsonResponse(
            {
                'ok': True,
                'page': page_data['page'],
                'total': page_data['total'],
                'has_next': page_data['has_next'],
                'next_page': page_data['page'] + 1 if page_data['has_next'] else None,
                'items_html': html,
                'count': len(page_data['items']),
            }
        )
    except Exception:
        return _json_error('We could not load more articles right now. Please try again.', 500)


@require_GET
def api_faq_list(request):
    scope = (request.GET.get('scope') or 'site').strip() or 'site'
    page = _page_int(request.GET.get('page'), 1)
    try:
        page_data = catalog.paginate(
            catalog.get_faqs(scope),
            page=page,
            page_size=catalog.PAGE_SIZE_FAQ,
        )
        html = render_to_string(
            'website/partials/faq_items.html',
            {'faqs': page_data['items']},
            request=request,
        )
        return JsonResponse(
            {
                'ok': True,
                'page': page_data['page'],
                'total': page_data['total'],
                'has_next': page_data['has_next'],
                'next_page': page_data['page'] + 1 if page_data['has_next'] else None,
                'items_html': html,
                'count': len(page_data['items']),
            }
        )
    except Exception:
        return _json_error('We could not load more questions right now. Please try again.', 500)


def page_not_found(request, exception):
    return render(request, '404.html', status=404)


def server_error(request):
    return render(request, '500.html', status=500)
