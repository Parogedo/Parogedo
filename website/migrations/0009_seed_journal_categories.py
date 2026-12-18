from django.db import migrations


DEFAULT_CATEGORIES = (
    ('websites', 'Websites', 0),
    ('business', 'Business software', 1),
    ('automation', 'Automation', 2),
    ('process', 'Process', 3),
    ('culture', 'Culture', 4),
    ('news', 'News', 5),
)


def seed_journal_categories(apps, schema_editor):
    JournalCategory = apps.get_model('website', 'JournalCategory')
    for slug, label, sort_order in DEFAULT_CATEGORIES:
        JournalCategory.objects.get_or_create(
            slug=slug,
            defaults={
                'label': label,
                'sort_order': sort_order,
                'is_published': True,
            },
        )


def unseed_journal_categories(apps, schema_editor):
    # Keep categories that were already in use. Reverse only removes unused defaults.
    JournalCategory = apps.get_model('website', 'JournalCategory')
    JournalPost = apps.get_model('website', 'JournalPost')
    used_ids = set(
        JournalPost.objects.filter(categories__isnull=False).values_list(
            'categories__id',
            flat=True,
        )
    )
    JournalCategory.objects.filter(
        slug__in=[slug for slug, _label, _order in DEFAULT_CATEGORIES],
    ).exclude(id__in=used_ids).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('website', '0008_project_ordering_without_sort'),
    ]

    operations = [
        migrations.RunPython(seed_journal_categories, unseed_journal_categories),
    ]
