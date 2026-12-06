"""Remove demo CMS rows that should not live on production.

Keeps FAQs. Deletes projects (and gallery), journal posts/categories,
testimonials, and clients/partners unless you pass --keep-* flags.
"""

from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db.models import ProtectedError

from website.models import (
    Client,
    JournalCategory,
    JournalPost,
    Project,
    Testimonial,
)


class Command(BaseCommand):
    help = (
        'Delete demo projects, journal, testimonials, and clients. '
        'FAQs are kept. Use on the VPS after an accidental full seed.'
    )

    def add_arguments(self, parser):
        parser.add_argument(
            '--yes',
            action='store_true',
            help='Actually delete (without this flag, only prints counts).',
        )
        parser.add_argument('--keep-projects', action='store_true')
        parser.add_argument('--keep-journal', action='store_true')
        parser.add_argument('--keep-testimonials', action='store_true')
        parser.add_argument('--keep-clients', action='store_true')

    def handle(self, *args, **options):
        dry_run = not options['yes']
        plan = []

        if not options['keep_testimonials']:
            plan.append(('testimonials', Testimonial.objects.all()))
        if not options['keep_projects']:
            plan.append(('projects', Project.objects.all()))
        if not options['keep_journal']:
            plan.append(('journal_posts', JournalPost.objects.all()))
            plan.append(('journal_categories', JournalCategory.objects.all()))
        if not options['keep_clients']:
            plan.append(('clients', Client.objects.all()))

        for label, qs in plan:
            count = qs.count()
            if dry_run:
                self.stdout.write(f'Would delete {count} {label}')
                continue
            try:
                deleted, details = qs.delete()
            except ProtectedError as exc:
                self.stderr.write(self.style.ERROR(f'Failed deleting {label}: {exc}'))
                continue
            self.stdout.write(
                self.style.SUCCESS(f'Deleted {label}: {deleted} rows {details}')
            )

        if dry_run:
            self.stdout.write(
                self.style.WARNING(
                    'Dry run only. Re-run with --yes to delete. FAQs are never removed.'
                )
            )
        else:
            self.stdout.write(self.style.SUCCESS('Demo content cleared. FAQs kept.'))
