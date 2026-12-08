"""Seed site FAQs only (idempotent). Demo projects/journal/clients are not seeded."""

from __future__ import annotations

from django.core.management.base import BaseCommand

from website import content
from website.models import FaqItem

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
            'Four focused lines of work: Websites (landing pages, business sites, and '
            'custom web apps); App Development (companion apps, field tools, and platforms); '
            'Business Software (operations systems, modules, and reporting); and AI Automation '
            '(workflows, assistants, and document pipelines). We also partner selectively '
            'through Ventures — expertise for an agreed stake.'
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


class Command(BaseCommand):
    help = 'Seed FAQ items only (site + venture). Does not create projects, journal, or partners.'

    def handle(self, *args, **options):
        count = self._seed_faqs()
        self.stdout.write(self.style.SUCCESS(f'Seed complete. faqs: {count}'))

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
