"""Idempotently seed CMS models from website.content and static assets."""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from website import content
from website.models import (
    Client,
    FaqItem,
    JournalCategory,
    JournalPost,
    Project,
    ProjectGalleryImage,
    ServiceVertical,
    SitePageContent,
    Testimonial,
)

SITE_FAQS = [
    {
        'question': 'Where are you based?',
        'answer': (
            'Parogedo is based in Nairobi. We work with operators and founders across '
            'Kenya and the region — on-site or remotely, depending on what the brief needs.'
        ),
    },
    {
        'question': 'What services do you offer?',
        'answer': (
            'Three focused lines of work: Websites (landing pages, business sites, and '
            'custom web apps); Business Software (operations systems, modules, and '
            'reporting); and AI Automation (workflows, assistants, and document pipelines). '
            'We also partner selectively through Ventures — expertise for an agreed stake.'
        ),
    },
    {
        'question': 'What do you need for a quote?',
        'answer': (
            'Share the problem, goals, timeline, and any systems you already use. '
            'We’ll reply within 24 business hours with a package, quote, or clear next '
            'step — no hidden fees.'
        ),
    },
    {
        'question': 'Do you work outside Nairobi?',
        'answer': (
            'Yes. We’re rooted in Nairobi but work with teams across Kenya and East Africa. '
            'Delivery can be remote or on-site; travel and logistics are scoped into the '
            'quote when needed.'
        ),
    },
    {
        'question': 'How soon can you start?',
        'answer': (
            'Timing depends on the brief and our current slate. Once we understand the '
            'project, we’ll propose a realistic schedule — from first call to delivery — '
            'and keep you updated as dates lock in.'
        ),
    },
]

SERVICE_DETAIL_BY_URL = {
    'website:service_web_digital': content.WEB_DIGITAL_SERVICE,
    'website:service_app_development': content.APP_DEVELOPMENT_SERVICE,
    'website:service_business_software': content.BUSINESS_SOFTWARE_SERVICE,
    'website:service_ai_automation': content.AI_AUTOMATION_SERVICE,
}

CLIENT_NAME_BY_STEM = {
    'bappy-pilau': 'Bappy Pilau & Bhajia',
    'elimu-house': 'Elimu House',
    'extrapaints': 'Extra Paints',
    'goodnews': 'Good News',
}


def _title_from_stem(stem: str) -> str:
    if stem in CLIENT_NAME_BY_STEM:
        return CLIENT_NAME_BY_STEM[stem]
    for logo in content.CLIENT_LOGOS:
        image = logo.get('image') or ''
        if Path(image).stem == stem:
            return logo['name']
    return re.sub(r'[-_]+', ' ', stem).strip().title()


class Command(BaseCommand):
    help = 'Seed site CMS content from website.content (idempotent).'

    def handle(self, *args, **options):
        counts = {}
        counts['clients'] = self._seed_clients()
        counts['service_verticals'] = self._seed_service_verticals()
        counts['projects'] = self._seed_projects()
        counts['journal_categories'] = self._seed_journal_categories()
        counts['journal_posts'] = self._seed_journal_posts()
        counts['testimonials'] = self._seed_testimonials()
        counts['faqs'] = self._seed_faqs()
        counts['site_page_content'] = self._seed_page_content()

        self.stdout.write(self.style.SUCCESS('Seed complete.'))
        for key, value in counts.items():
            self.stdout.write(f'  {key}: {value}')

    def _seed_clients(self) -> int:
        clients_dir = Path(settings.BASE_DIR) / 'static' / 'img' / 'clients'
        logos = []
        if clients_dir.is_dir():
            # Prefer WebP when both formats exist for the same stem.
            by_stem = {}
            for path in sorted(clients_dir.glob('*')):
                if path.suffix.lower() not in {'.webp', '.png', '.jpg', '.jpeg'}:
                    continue
                current = by_stem.get(path.stem)
                if current is None or path.suffix.lower() == '.webp':
                    by_stem[path.stem] = path
            logos = [by_stem[key] for key in sorted(by_stem)]

        # Prefer names from CLIENT_LOGOS when present.
        logo_names = {
            Path(item['image']).stem: item['name']
            for item in content.CLIENT_LOGOS
            if item.get('image')
        }

        count = 0
        for index, path in enumerate(logos):
            stem = path.stem
            name = logo_names.get(stem) or _title_from_stem(stem)
            slug = slugify(stem) or slugify(name) or f'client-{index + 1}'
            logo_path = f'img/clients/{path.name}'
            Client.objects.update_or_create(
                slug=slug,
                defaults={
                    'name': name,
                    'logo_path': logo_path,
                    'sort_order': index,
                    'is_published': True,
                },
            )
            count += 1
        return count

    def _seed_service_verticals(self) -> int:
        count = 0
        for index, item in enumerate(content.SERVICE_VERTICALS):
            url_name = item['url_name']
            ServiceVertical.objects.update_or_create(
                url_name=url_name,
                defaults={
                    'title': item['title'],
                    'problem': item['problem'],
                    'starting_price': item['starting_price'],
                    'image_path': item.get('image') or '',
                    'scope_summary': item.get('scope_summary') or '',
                    'tiers': list(item.get('tiers') or []),
                    'detail': dict(SERVICE_DETAIL_BY_URL.get(url_name) or {}),
                    'sort_order': index,
                    'is_published': True,
                },
            )
            count += 1
        return count

    def _seed_projects(self) -> int:
        featured_order = {
            slug: index
            for index, slug in enumerate(content._FEATURED_SLUGS)
        }
        clients_by_name = {
            client.name.lower(): client
            for client in Client.objects.all()
        }

        count = 0
        for index, study in enumerate(content.CASE_STUDIES):
            slug = study['slug']
            partnership = study.get('partnership') or {}
            partner_name = (partnership.get('name') or '').strip()
            client = clients_by_name.get(partner_name.lower()) if partner_name else None

            kind = (study.get('kind') or study.get('project_kind') or 'client')
            kind = str(kind).strip().lower()
            if kind not in {'client', 'demo'}:
                kind = 'client'

            gallery = study.get('gallery')
            if gallery is None:
                gallery = []

            category_id = study.get('category_id') or Project.Category.WEB
            if category_id not in Project.Category.values:
                category_id = Project.Category.WEB

            project, _created = Project.objects.update_or_create(
                slug=slug,
                defaults={
                    'title': study['title'],
                    'category': study.get('category')
                    or dict(Project.Category.choices).get(category_id, ''),
                    'category_id': category_id,
                    'problem': study.get('problem') or '',
                    'outcome': study.get('outcome') or '',
                    'card_color': study.get('card_color') or '#1e3a8a',
                    'kind': kind,
                    'is_venture': bool(study.get('venture')),
                    'is_featured': slug in featured_order,
                    'featured_order': featured_order.get(slug, 0),
                    'sort_order': index,
                    'is_published': True,
                    'hero_image_path': study.get('hero_image') or study.get('image') or '',
                    'hero_video_path': study.get('hero_video') or '',
                    'client': client,
                    'partnership_name': partner_name,
                    'partnership_logo_path': partnership.get('logo') or '',
                    'partnership_url': (
                        partnership.get('url') or partnership.get('link') or ''
                    ),
                    'stack': list(study.get('stack') or []),
                    'industry': study.get('industry') or '',
                    'location': study.get('location') or '',
                    'services_delivered': list(study.get('services_delivered') or []),
                    'delivery_sla': study.get('delivery_sla') or '',
                    'challenge': study.get('challenge') or '',
                    'challenge_points': list(study.get('challenge_points') or []),
                    'architecture': study.get('architecture') or '',
                    'approach_points': list(study.get('approach_points') or []),
                    'phases': list(study.get('phases') or []),
                    'deliverables': list(study.get('deliverables') or []),
                    'impact': list(study.get('impact') or []),
                    'gallery': list(gallery),
                    'showcase': list(study.get('showcase') or []),
                    'demo_url': study.get('demo_url') or '',
                    'live_url': study.get('live_url') or study.get('external_url') or '',
                    'external_label': study.get('external_label') or '',
                },
            )

            # Prefer structured gallery rows over legacy JSON for admin UX.
            if gallery and not project.gallery_images.exists():
                for order, item in enumerate(gallery):
                    if not isinstance(item, dict):
                        continue
                    image_path = (item.get('image') or '').strip()
                    if not image_path:
                        continue
                    ProjectGalleryImage.objects.create(
                        project=project,
                        image_path=image_path,
                        caption=(
                            item.get('caption')
                            or item.get('detail')
                            or item.get('label')
                            or ''
                        ),
                        sort_order=order,
                    )
            count += 1
        return count

    def _seed_journal_categories(self) -> int:
        count = 0
        order = 0
        for item in content.JOURNAL_FILTERS:
            cat_id = item.get('id')
            if not cat_id or cat_id == 'all':
                continue
            JournalCategory.objects.update_or_create(
                slug=cat_id,
                defaults={
                    'label': item.get('label') or cat_id.title(),
                    'sort_order': order,
                    'is_published': True,
                },
            )
            order += 1
            count += 1
        return count

    def _seed_journal_posts(self) -> int:
        categories = {
            category.slug: category
            for category in JournalCategory.objects.all()
        }
        count = 0
        for index, post in enumerate(content._JOURNAL_POSTS):
            published = date.fromisoformat(post['date'])
            obj, _created = JournalPost.objects.update_or_create(
                slug=post['slug'],
                defaults={
                    'title': post['title'],
                    'published_at': published,
                    'image_path': post.get('image') or '',
                    'excerpt': post.get('excerpt') or '',
                    'body': post.get('body') or '',
                    'card_color': post.get('card_color') or '',
                    'is_featured': bool(post.get('featured')) or index == 0,
                    'sort_order': index,
                    'is_published': True,
                },
            )
            linked = []
            for cat_id in post.get('categories') or []:
                category = categories.get(cat_id)
                if category is not None:
                    linked.append(category)
            obj.categories.set(linked)
            count += 1
        return count

    def _seed_testimonials(self) -> int:
        projects = {
            project.slug: project
            for project in Project.objects.all()
        }
        count = 0
        for index, item in enumerate(content.TESTIMONIALS):
            project_slug = item.get('project_slug') or ''
            Testimonial.objects.update_or_create(
                name=item['name'],
                company=item.get('company') or '',
                defaults={
                    'quote': item['quote'],
                    'role': item.get('role') or '',
                    'logo_path': item.get('logo') or '',
                    'avatar_path': item.get('avatar') or '',
                    'initials': item.get('initials') or '',
                    'project': projects.get(project_slug),
                    'metrics': list(item.get('metrics') or []),
                    'sort_order': index,
                    'is_published': True,
                },
            )
            count += 1
        return count

    def _seed_faqs(self) -> int:
        count = 0
        for index, item in enumerate(SITE_FAQS):
            FaqItem.objects.update_or_create(
                scope=FaqItem.Scope.SITE,
                question=item['question'],
                defaults={
                    'answer': item['answer'],
                    'sort_order': index,
                    'is_published': True,
                },
            )
            count += 1

        for index, item in enumerate(content.VENTURE.get('faqs') or []):
            FaqItem.objects.update_or_create(
                scope=FaqItem.Scope.VENTURE,
                question=item['question'],
                defaults={
                    'answer': item['answer'],
                    'sort_order': index,
                    'is_published': True,
                },
            )
            count += 1
        return count

    def _seed_page_content(self) -> int:
        venture = dict(content.VENTURE)
        venture.pop('faqs', None)

        payloads = {
            'about': ('About', content.ABOUT),
            'lifecycle': ('Lifecycle steps', content.LIFECYCLE_STEPS),
            'venture': ('Venture', venture),
            'retainers': ('Retainers', content.RETAINERS),
            'work_filters': ('Work filters', content.WORK_FILTERS),
            'journal_filters': ('Journal filters', content.JOURNAL_FILTERS),
        }
        count = 0
        for key, (label, data) in payloads.items():
            SitePageContent.objects.update_or_create(
                key=key,
                defaults={
                    'label': label,
                    'data': data,
                },
            )
            count += 1
        return count
