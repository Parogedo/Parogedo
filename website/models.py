from django.db import models


class ProjectInquiry(models.Model):
    class InquiryType(models.TextChoices):
        QUICK = 'quick', 'Quick Message'
        BRIEF = 'brief', 'Detailed Project Brief'

    class Timeline(models.TextChoices):
        IMMEDIATE = 'immediate', 'Under 2 weeks'
        STANDARD = 'standard', '2–6 weeks'
        FLEXIBLE = 'flexible', 'Flexible'

    inquiry_type = models.CharField(
        max_length=16,
        choices=InquiryType.choices,
        default=InquiryType.BRIEF,
    )
    full_name = models.CharField(max_length=120)
    company_name = models.CharField(max_length=160, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    services = models.JSONField(default=list, blank=True)
    problem_scope = models.TextField()
    investment_bracket = models.CharField(max_length=80, blank=True)
    timeline = models.CharField(
        max_length=20,
        choices=Timeline.choices,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_reviewed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Project inquiries'

    def __str__(self):
        return f'{self.full_name} · {self.get_inquiry_type_display()} · {self.created_at:%Y-%m-%d}'


def venture_deck_upload_to(instance, filename):
    from django.utils import timezone

    safe_name = filename.replace(' ', '_')
    stamp = timezone.now().strftime('%Y/%m')
    return f'venture_applications/{stamp}/{safe_name}'


class VentureApplication(models.Model):
    class Stage(models.TextChoices):
        IDEA = 'idea', 'Idea stage'
        RESEARCH = 'research', 'Research and validation'
        PROTOTYPE = 'prototype', 'Prototype stage'
        MVP = 'mvp', 'MVP already developed'
        EXISTING = 'existing', 'Existing business seeking a technical partner'

    class ProductType(models.TextChoices):
        WEBSITE = 'website', 'Website'
        MOBILE = 'mobile', 'Mobile application'
        SAAS = 'saas', 'SaaS platform'
        BUSINESS = 'business', 'Business system'
        OTHER = 'other', 'Other'

    class TimeCommitment(models.TextChoices):
        FULL = 'full', 'Full-time on this'
        PART = 'part', 'Part-time / alongside other work'
        EVENINGS = 'evenings', 'Evenings and weekends'
        EXPLORING = 'exploring', 'Still exploring capacity'

    # Founder
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    location = models.CharField(max_length=120)
    linkedin_or_background = models.CharField(max_length=255, blank=True)

    # Startup
    startup_name = models.CharField(max_length=160)
    industry = models.CharField(max_length=120)
    stage = models.CharField(max_length=20, choices=Stage.choices)
    website_or_product_url = models.URLField(blank=True)

    # Opportunity
    problem = models.TextField()
    who_has_problem = models.TextField()
    proposed_solution = models.TextField()
    intended_customers = models.TextField()
    revenue_idea = models.TextField()
    current_workaround = models.TextField(blank=True)
    customer_validation = models.TextField(blank=True)

    # Commitment
    founder_role = models.CharField(max_length=200)
    time_commitment = models.CharField(max_length=20, choices=TimeCommitment.choices)
    owns_ops = models.BooleanField(
        default=True,
        help_text='Willing to own business development and operations',
    )
    has_cofounders = models.BooleanField(default=False)
    cofounders_detail = models.CharField(max_length=255, blank=True)

    # Product (asked on follow-up call — see VENTURE_FOLLOWUP.md)
    product_type = models.CharField(
        max_length=20,
        choices=ProductType.choices,
        blank=True,
        default='',
    )
    mvp_features = models.TextField(blank=True, default='')
    has_docs_or_designs = models.BooleanField(default=False)
    launch_window = models.CharField(max_length=120, blank=True)

    # Why us
    why_partner = models.TextField()
    anything_else = models.TextField(blank=True)
    pitch_deck = models.FileField(
        upload_to=venture_deck_upload_to,
        blank=True,
        null=True,
    )

    consent_acknowledged = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_reviewed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Venture applications'

    def __str__(self):
        return f'{self.startup_name} · {self.full_name} · {self.created_at:%Y-%m-%d}'


def client_logo_upload_to(instance, filename):
    safe_name = filename.replace(' ', '_')
    return f'clients/{safe_name}'


def project_hero_upload_to(instance, filename):
    safe_name = filename.replace(' ', '_')
    return f'projects/{instance.slug}/{safe_name}'


def project_gallery_upload_to(instance, filename):
    safe_name = filename.replace(' ', '_')
    slug = instance.project.slug if getattr(instance, 'project_id', None) else 'draft'
    return f'projects/{slug}/gallery/{safe_name}'


def journal_image_upload_to(instance, filename):
    safe_name = filename.replace(' ', '_')
    return f'journal/{instance.slug}/{safe_name}'


def service_image_upload_to(instance, filename):
    safe_name = filename.replace(' ', '_')
    return f'services/{safe_name}'


def testimonial_media_upload_to(instance, filename):
    safe_name = filename.replace(' ', '_')
    return f'testimonials/{safe_name}'


class Client(models.Model):
    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=160, unique=True)
    logo = models.ImageField(upload_to=client_logo_upload_to, blank=True, null=True)
    logo_path = models.CharField(
        max_length=255,
        blank=True,
        help_text='Static path fallback, e.g. img/clients/logo.png',
    )
    website_url = models.URLField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['sort_order', 'name']
        verbose_name = 'Client / partner'
        verbose_name_plural = 'Clients & partners'

    def __str__(self):
        return self.name


class Project(models.Model):
    class Kind(models.TextChoices):
        CLIENT = 'client', 'Client project'
        DEMO = 'demo', 'Demo product'

    class Category(models.TextChoices):
        WEB = 'web', 'Websites'
        APPS = 'apps', 'Apps'
        SOFTWARE = 'software', 'Software'
        AUTOMATION = 'automation', 'Automation'

    slug = models.SlugField(max_length=160, unique=True)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=80)
    category_id = models.CharField(
        max_length=40,
        db_index=True,
        choices=Category.choices,
        default=Category.WEB,
    )
    problem = models.TextField()
    outcome = models.TextField()
    card_color = models.CharField(max_length=20, blank=True, default='#1e3a8a')
    kind = models.CharField(
        max_length=16,
        choices=Kind.choices,
        default=Kind.CLIENT,
    )
    is_venture = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    featured_order = models.PositiveIntegerField(default=0)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    hero_image = models.ImageField(
        upload_to=project_hero_upload_to,
        blank=True,
        null=True,
    )
    hero_image_path = models.CharField(max_length=255, blank=True)
    hero_video = models.FileField(
        upload_to=project_hero_upload_to,
        blank=True,
        null=True,
    )
    hero_video_path = models.CharField(max_length=255, blank=True)

    client = models.ForeignKey(
        Client,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='projects',
    )
    partnership_name = models.CharField(max_length=160, blank=True)
    partnership_logo_path = models.CharField(max_length=255, blank=True)
    partnership_url = models.URLField(blank=True)

    stack = models.JSONField(default=list, blank=True)
    industry = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    services_delivered = models.JSONField(default=list, blank=True)
    delivery_sla = models.CharField(max_length=80, blank=True)

    challenge = models.TextField(blank=True)
    challenge_points = models.JSONField(default=list, blank=True)
    architecture = models.TextField(blank=True)
    approach_points = models.JSONField(default=list, blank=True)
    phases = models.JSONField(default=list, blank=True)
    deliverables = models.JSONField(default=list, blank=True)
    impact = models.JSONField(default=list, blank=True)
    gallery = models.JSONField(default=list, blank=True)
    showcase = models.JSONField(default=list, blank=True)

    demo_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    external_label = models.CharField(max_length=80, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', '-updated_at', 'title']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects & demos'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # Keep the visible label in sync with the selected filter id.
        label = dict(self.Category.choices).get(self.category_id)
        if label:
            self.category = label
        super().save(*args, **kwargs)


class ProjectGalleryImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='gallery_images',
    )
    image = models.ImageField(
        upload_to=project_gallery_upload_to,
        blank=True,
        null=True,
    )
    image_path = models.CharField(
        max_length=255,
        blank=True,
        help_text='Optional static path fallback, e.g. img/work/project/frame.jpg',
    )
    caption = models.CharField(max_length=240, blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['sort_order', 'id']
        verbose_name = 'Gallery image'
        verbose_name_plural = 'Gallery images'

    def __str__(self):
        return self.caption or f'Gallery image #{self.pk or "new"}'


class JournalCategory(models.Model):
    slug = models.SlugField(max_length=40, unique=True)
    label = models.CharField(max_length=80)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['sort_order', 'label']
        verbose_name_plural = 'Journal categories'

    def __str__(self):
        return self.label


class JournalPost(models.Model):
    slug = models.SlugField(max_length=200, unique=True)
    title = models.CharField(max_length=240)
    published_at = models.DateField()
    image = models.ImageField(
        upload_to=journal_image_upload_to,
        blank=True,
        null=True,
    )
    image_path = models.CharField(max_length=255, blank=True)
    excerpt = models.TextField()
    body = models.TextField(help_text='Markdown body')
    card_color = models.CharField(max_length=20, blank=True)
    categories = models.ManyToManyField(
        JournalCategory,
        blank=True,
        related_name='posts',
    )
    is_featured = models.BooleanField(
        default=False,
        help_text='Featured posts appear first within each journal category.',
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', '-published_at', 'title']
        verbose_name = 'Journal article'
        verbose_name_plural = 'Journal articles'

    def __str__(self):
        return self.title


class FaqItem(models.Model):
    class Scope(models.TextChoices):
        SITE = 'site', 'Site'
        VENTURE = 'venture', 'Venture'

    scope = models.CharField(
        max_length=20,
        choices=Scope.choices,
        default=Scope.SITE,
        db_index=True,
    )
    question = models.CharField(max_length=300)
    answer = models.TextField()
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['scope', 'sort_order', 'id']
        verbose_name = 'FAQ item'
        verbose_name_plural = 'FAQ items'

    def __str__(self):
        return f'[{self.scope}] {self.question}'


class Testimonial(models.Model):
    quote = models.TextField()
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True)
    company = models.CharField(max_length=160, blank=True)
    logo = models.ImageField(
        upload_to=testimonial_media_upload_to,
        blank=True,
        null=True,
    )
    logo_path = models.CharField(max_length=255, blank=True)
    avatar = models.ImageField(
        upload_to=testimonial_media_upload_to,
        blank=True,
        null=True,
    )
    avatar_path = models.CharField(max_length=255, blank=True)
    initials = models.CharField(max_length=8, blank=True)
    project = models.ForeignKey(
        Project,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='testimonials',
    )
    metrics = models.JSONField(default=list, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f'{self.name} · {self.company or "Testimonial"}'


class ServiceVertical(models.Model):
    title = models.CharField(max_length=120)
    problem = models.TextField()
    starting_price = models.CharField(max_length=80)
    url_name = models.CharField(max_length=120, unique=True)
    image = models.ImageField(
        upload_to=service_image_upload_to,
        blank=True,
        null=True,
    )
    image_path = models.CharField(max_length=255, blank=True)
    scope_summary = models.CharField(max_length=255, blank=True)
    tiers = models.JSONField(default=list, blank=True)
    detail = models.JSONField(
        default=dict,
        blank=True,
        help_text='Full service page payload (packages, offerings, addons, etc.)',
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['sort_order', 'title']
        verbose_name = 'Service'
        verbose_name_plural = 'Services'

    def __str__(self):
        return self.title


class SitePageContent(models.Model):
    key = models.SlugField(max_length=80, unique=True)
    label = models.CharField(max_length=120, blank=True)
    data = models.JSONField(default=dict, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['key']
        verbose_name_plural = 'Site page content'

    def __str__(self):
        return self.label or self.key
