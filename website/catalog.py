"""DB-backed content accessors returning template-compatible dicts."""

from __future__ import annotations

from math import ceil
from pathlib import Path

import markdown
from django.conf import settings

from .models import (
    Client,
    FaqItem,
    JournalCategory,
    JournalPost,
    Project,
    ServiceVertical,
    SitePageContent,
    Testimonial,
)

PAGE_SIZE_JOURNAL = 8
PAGE_SIZE_WORK = 8
PAGE_SIZE_FAQ = 8

_STATIC_ROOT = Path(settings.BASE_DIR) / 'static'

_JOURNAL_CARD_COLORS = (
    '#1e3a8a',
    '#1e40af',
    '#2563eb',
    '#3b82f6',
    '#1d4ed8',
    '#172554',
)


def _same_party(left: str, right: str) -> bool:
    def _norm(value: str) -> str:
        return ''.join(ch for ch in (value or '').casefold() if ch.isalnum())

    left_key = _norm(left)
    right_key = _norm(right)
    return bool(left_key) and left_key == right_key


def _static_file_exists(path: str | None) -> bool:
    if not path:
        return False
    return (_STATIC_ROOT / path).is_file()


def _resolve_media(upload, path_fallback: str | None = None):
    """Prefer uploaded media URL; else static-relative path when the file exists.

    Templates should render via the `asset_url` tag so both `/media/...`
    and static-relative paths work.
    """
    if upload:
        try:
            url = upload.url
        except ValueError:
            url = None
        if url:
            return url
    if path_fallback and _static_file_exists(path_fallback):
        return path_fallback
    return None


def _page_content(key: str, default=None):
    row = SitePageContent.objects.filter(key=key).first()
    if row is None:
        return default if default is not None else {}
    return row.data if row.data is not None else (default if default is not None else {})


def paginate(seq, page=1, page_size=PAGE_SIZE_WORK):
    """Return a simple pagination dict for a sequence."""
    items = list(seq)
    try:
        page = int(page)
    except (TypeError, ValueError):
        page = 1
    try:
        page_size = int(page_size)
    except (TypeError, ValueError):
        page_size = PAGE_SIZE_WORK

    page = max(page, 1)
    page_size = max(page_size, 1)
    total = len(items)
    total_pages = max(ceil(total / page_size), 1) if total else 1
    if page > total_pages:
        page = total_pages
    start = (page - 1) * page_size
    end = start + page_size
    has_next = page < total_pages
    return {
        'items': items[start:end],
        'page': page,
        'page_size': page_size,
        'total': total,
        'total_pages': total_pages,
        'has_previous': page > 1,
        'has_next': has_next,
        'next_page': page + 1 if has_next else None,
        'previous_page': page - 1 if page > 1 else None,
    }


def get_clients():
    """Homepage partner strip — uploaded logos only (no static path fallback)."""
    clients = []
    for client in Client.objects.filter(is_published=True):
        if not client.logo:
            continue
        try:
            image = client.logo.url
        except ValueError:
            continue
        if not image:
            continue
        clients.append(
            {
                'name': client.name,
                'slug': client.slug,
                'image': image,
                'website_url': client.website_url or '',
            }
        )
    return clients


def get_service_verticals():
    verticals = []
    for item in ServiceVertical.objects.filter(is_published=True):
        verticals.append(
            {
                'title': item.title,
                'problem': item.problem,
                'starting_price': item.starting_price,
                'url_name': item.url_name,
                'image': _resolve_media(item.image, item.image_path),
                'scope_summary': item.scope_summary,
                'tiers': list(item.tiers or []),
            }
        )
    return verticals


def get_service_detail(url_name: str):
    item = ServiceVertical.objects.filter(
        is_published=True,
        url_name=url_name,
    ).first()
    if item is None:
        return None
    detail = dict(item.detail or {})
    return detail or None


def _project_gallery(project: Project):
    # Prefer uploaded gallery rows from admin.
    uploaded = []
    for item in project.gallery_images.all():
        image = _resolve_media(item.image, item.image_path)
        if not image:
            continue
        uploaded.append(
            {
                'image': image,
                'caption': (item.caption or '').strip(),
            }
        )
    if uploaded:
        return uploaded

    # Legacy JSON gallery / showcase fallback (seed or older records).
    raw_gallery = project.gallery
    if raw_gallery is None or raw_gallery == []:
        raw_gallery = [
            {
                'image': item.get('image'),
                'caption': (
                    item.get('caption')
                    or item.get('detail')
                    or item.get('label')
                    or ''
                ),
            }
            for item in (project.showcase or [])
        ]

    gallery = []
    for item in raw_gallery or []:
        image_path = item.get('image') if isinstance(item, dict) else None
        image = None
        if image_path:
            if str(image_path).startswith(('/media/', 'http://', 'https://')):
                image = image_path
            elif _static_file_exists(image_path):
                image = image_path
        if not image:
            continue
        gallery.append(
            {
                'image': image,
                'caption': (
                    item.get('caption')
                    or item.get('detail')
                    or item.get('label')
                    or ''
                ),
            }
        )
    return gallery


def _serialize_project(project: Project) -> dict:
    kind = (project.kind or Project.Kind.CLIENT).strip().lower()
    if kind not in {Project.Kind.CLIENT, Project.Kind.DEMO}:
        kind = Project.Kind.CLIENT
    is_demo = kind == Project.Kind.DEMO

    hero_image = _resolve_media(project.hero_image, project.hero_image_path)
    hero_video = _resolve_media(project.hero_video, project.hero_video_path)

    data = {
        'slug': project.slug,
        'title': project.title,
        'category': project.category,
        'category_id': project.category_id,
        'problem': project.problem,
        'outcome': project.outcome,
        'card_color': project.card_color or '#1e3a8a',
        'kind': kind,
        'is_demo': is_demo,
        'venture': bool(project.is_venture),
        'hero_image': hero_image,
        'hero_video': hero_video,
        'stack': list(project.stack or []),
        'industry': project.industry or '',
        'location': project.location or '',
        'services_delivered': list(project.services_delivered or []),
        'delivery_sla': project.delivery_sla or '',
        'challenge': project.challenge or '',
        'challenge_points': list(project.challenge_points or []),
        'architecture': project.architecture or '',
        'approach_points': list(project.approach_points or []),
        'phases': list(project.phases or []),
        'deliverables': list(project.deliverables or []),
        'impact': list(project.impact or []),
        'showcase': list(project.showcase or []),
        'gallery': _project_gallery(project),
    }

    external_url = (
        (project.demo_url or '').strip()
        or (project.live_url or '').strip()
    )
    data['external_url'] = external_url or None
    data['demo_url'] = (project.demo_url or '').strip()
    if data['external_url']:
        data['external_label'] = (
            project.external_label
            or ('Explore demo' if is_demo else 'View live site')
        )

    if is_demo:
        data.pop('partnership', None)
    else:
        partner_name = (project.partnership_name or '').strip()
        client_name = project.client.name if project.client_id else ''
        if partner_name and _same_party(partner_name, client_name):
            partner_name = ''
        if partner_name:
            partner_url = (project.partnership_url or '').strip() or None
            data['partnership'] = {
                'name': partner_name,
                'url': partner_url,
                'logo': _resolve_media(None, project.partnership_logo_path),
            }

    return data


def get_projects(*, category_id=None, venture=None, featured=None):
    qs = (
        Project.objects.filter(is_published=True)
        .select_related('client')
        .prefetch_related('gallery_images')
        .order_by('-is_featured', '-updated_at', 'title')
    )
    if category_id:
        qs = qs.filter(category_id=category_id)
    if venture is not None:
        qs = qs.filter(is_venture=bool(venture))
    if featured is not None:
        qs = qs.filter(is_featured=bool(featured))
        if featured:
            qs = qs.order_by('featured_order', '-updated_at', 'title')
    return [_serialize_project(project) for project in qs]


def get_project(slug: str):
    project = (
        Project.objects.filter(is_published=True, slug=slug)
        .select_related('client')
        .prefetch_related('gallery_images')
        .first()
    )
    if project is None:
        return None
    return _serialize_project(project)


def get_related_projects(slug: str, limit: int = 3):
    current = get_project(slug)
    if current is None:
        return []

    others = [
        project
        for project in get_projects()
        if project['slug'] != slug
    ]
    same = [
        project
        for project in others
        if project.get('category_id') == current.get('category_id')
    ]
    rest = [
        project
        for project in others
        if project.get('category_id') != current.get('category_id')
    ]
    return (same + rest)[:limit]


def get_featured_projects():
    featured = get_projects(featured=True)
    if featured:
        return featured
    # Fallback: preserve seed order via featured_order even if flag missing.
    return get_projects()[:4]


def get_work_filters():
    stored = _page_content('work_filters', default=[])
    filters = list(stored) if isinstance(stored, list) else []
    if not filters:
        filters = [
            {'id': 'all', 'label': 'All'},
            {'id': 'web', 'label': 'Websites'},
            {'id': 'apps', 'label': 'Apps'},
            {'id': 'software', 'label': 'Software'},
            {'id': 'automation', 'label': 'Automation'},
            {'id': 'venture', 'label': 'Venture'},
        ]

    projects = list(
        Project.objects.filter(is_published=True).values_list(
            'category_id',
            'is_venture',
        )
    )
    category_ids = {category_id for category_id, _ in projects if category_id}
    has_venture = any(is_venture for _, is_venture in projects)

    return [
        item
        for item in filters
        if item.get('id') == 'all'
        or (item.get('id') == 'venture' and has_venture)
        or item.get('id') in category_ids
    ]


def get_journal_filters():
    used_slugs = {
        slug
        for slug in JournalPost.objects.filter(
            is_published=True,
            categories__is_published=True,
        )
        .values_list('categories__slug', flat=True)
        .distinct()
        if slug
    }

    stored = _page_content('journal_filters', default=[])
    labels = {}
    stored_order = []
    if isinstance(stored, list):
        for item in stored:
            if not isinstance(item, dict):
                continue
            filter_id = item.get('id')
            if not filter_id:
                continue
            labels[filter_id] = item.get('label') or filter_id
            stored_order.append(filter_id)

    filters = [{'id': 'all', 'label': labels.get('all', 'All')}]
    categories = list(JournalCategory.objects.filter(is_published=True))
    if stored_order:
        rank = {filter_id: index for index, filter_id in enumerate(stored_order)}
        categories.sort(
            key=lambda category: (
                rank.get(category.slug, 10_000),
                category.sort_order,
                category.label,
            )
        )

    for category in categories:
        if category.slug not in used_slugs:
            continue
        filters.append(
            {
                'id': category.slug,
                'label': labels.get(category.slug, category.label),
            }
        )
    return filters


def _render_journal_body(body: str) -> str:
    text = body if isinstance(body, str) else '\n\n'.join(body)
    return markdown.markdown(
        text.strip(),
        extensions=['sane_lists', 'smarty', 'nl2br'],
        output_format='html5',
    )


def _serialize_journal_post(post: JournalPost) -> dict:
    categories = [
        {'id': category.slug, 'label': category.label}
        for category in post.categories.filter(is_published=True)
    ]
    slug = post.slug or ''
    card_color = post.card_color or _JOURNAL_CARD_COLORS[
        sum(ord(ch) for ch in slug) % len(_JOURNAL_CARD_COLORS)
    ]
    return {
        'slug': post.slug,
        'title': post.title,
        'date': post.published_at.isoformat(),
        'image': _resolve_media(post.image, post.image_path),
        'excerpt': post.excerpt,
        'body': post.body,
        'body_html': _render_journal_body(post.body),
        'card_color': card_color,
        'categories': categories,
        'featured': bool(post.is_featured),
    }


def get_journal_posts(*, category_id=None):
    qs = (
        JournalPost.objects.filter(is_published=True)
        .prefetch_related('categories')
        .order_by('-is_featured', '-published_at', 'title')
    )
    if category_id and category_id != 'all':
        qs = qs.filter(categories__slug=category_id).distinct()
    return [_serialize_journal_post(post) for post in qs]


def get_journal_post(slug: str):
    post = (
        JournalPost.objects.filter(is_published=True, slug=slug)
        .prefetch_related('categories')
        .first()
    )
    if post is None:
        return None
    return _serialize_journal_post(post)


def get_related_journal_posts(slug: str, limit: int = 3):
    current = get_journal_post(slug)
    if current is None:
        return []

    current_cats = {cat['id'] for cat in current.get('categories') or []}
    others = [post for post in get_journal_posts() if post['slug'] != slug]

    def score(post):
        cats = {cat['id'] for cat in post.get('categories') or []}
        return (
            1 if post.get('featured') else 0,
            len(current_cats & cats),
            post.get('date') or '',
        )

    others.sort(key=score, reverse=True)
    return others[:limit]


def get_testimonials():
    items = []
    for item in Testimonial.objects.filter(is_published=True).select_related('project'):
        entry = {
            'quote': item.quote,
            'name': item.name,
            'role': item.role,
            'company': item.company,
            'logo': _resolve_media(item.logo, item.logo_path) or '',
            'avatar': _resolve_media(item.avatar, item.avatar_path) or '',
            'initials': item.initials or '',
            'project_slug': item.project.slug if item.project_id else '',
            'metrics': list(item.metrics or []),
        }
        items.append(entry)
    return items


def get_faqs(scope: str = FaqItem.Scope.SITE):
    return [
        {
            'question': item.question,
            'answer': item.answer,
        }
        for item in FaqItem.objects.filter(is_published=True, scope=scope)
    ]


def get_about():
    from . import content

    # About narrative lives in code so copy stays human and consistent.
    return dict(content.ABOUT)


def get_lifecycle_steps():
    data = _page_content('lifecycle', default=[])
    return list(data) if isinstance(data, list) else []


def get_venture():
    venture = dict(_page_content('venture', default={}))
    venture['faqs'] = get_faqs(FaqItem.Scope.VENTURE)
    return venture


def get_retainers():
    return _page_content('retainers', default={})
