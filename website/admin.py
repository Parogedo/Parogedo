from django import forms
from django.contrib import admin, messages
from django.db.models import Count
from django.utils.html import format_html

from .models import (
    Client,
    FaqItem,
    JournalCategory,
    JournalPost,
    Project,
    ProjectGalleryImage,
    ProjectInquiry,
    Testimonial,
    VentureApplication,
)

admin.site.site_header = 'Parogedo'
admin.site.site_title = 'Parogedo'
admin.site.index_title = 'Manage site content'


def _optional(text):
    return f'{text} (optional)'


class NewlineListField(forms.CharField):
    """One item per line ↔ JSON list of strings."""

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('required', False)
        kwargs.setdefault(
            'widget',
            forms.Textarea(attrs={'rows': 4, 'style': 'font-family: ui-monospace, monospace'}),
        )
        super().__init__(*args, **kwargs)

    def prepare_value(self, value):
        if isinstance(value, list):
            return '\n'.join(str(item).strip() for item in value if str(item).strip())
        return value or ''

    def to_python(self, value):
        value = super().to_python(value)
        if not value:
            return []
        return [line.strip() for line in value.splitlines() if line.strip()]


class PairLinesField(forms.CharField):
    """`Left | Right` per line ↔ list of {left_key, right_key} dicts."""

    def __init__(self, *args, left_key='title', right_key='body', **kwargs):
        self.left_key = left_key
        self.right_key = right_key
        kwargs.setdefault('required', False)
        kwargs.setdefault(
            'widget',
            forms.Textarea(attrs={'rows': 5, 'style': 'font-family: ui-monospace, monospace'}),
        )
        super().__init__(*args, **kwargs)

    def prepare_value(self, value):
        if isinstance(value, list):
            lines = []
            for item in value:
                if not isinstance(item, dict):
                    continue
                left = str(item.get(self.left_key) or '').strip()
                right = str(item.get(self.right_key) or '').strip()
                if left or right:
                    lines.append(f'{left} | {right}' if right else left)
            return '\n'.join(lines)
        return value or ''

    def to_python(self, value):
        value = super().to_python(value)
        if not value:
            return []
        items = []
        for line in value.splitlines():
            line = line.strip()
            if not line:
                continue
            if '|' in line:
                left, right = line.split('|', 1)
            else:
                left, right = line, ''
            items.append(
                {
                    self.left_key: left.strip(),
                    self.right_key: right.strip(),
                }
            )
        return items


class ClientAdminForm(forms.ModelForm):
    class Meta:
        model = Client
        exclude = ('logo_path',)
        labels = {
            'name': 'Client / partner name',
            'website_url': 'Website URL',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'name': 'Shown in the logo strip and anywhere this partner is credited.',
            'slug': 'URL-safe id. Auto-filled from the name.',
            'logo': 'Required for the homepage strip. Upload SVG/PNG with a transparent background.',
            'website_url': _optional('External site, e.g. https://client.co.ke'),
            'sort_order': 'Lower numbers appear first.',
            'is_published': 'Unpublished clients stay in admin but are hidden on the site.',
        }
        widgets = {
            'website_url': forms.URLInput(
                attrs={'placeholder': 'https://example.com'}
            ),
        }

    def clean(self):
        cleaned = super().clean()
        logo = cleaned.get('logo')
        has_existing = bool(self.instance.pk and self.instance.logo)
        if cleaned.get('is_published') and not logo and not has_existing:
            self.add_error(
                'logo',
                'Upload a logo before publishing. Static logo paths are not used.',
            )
        return cleaned


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    form = ClientAdminForm
    list_display = ('name', 'website_url', 'sort_order', 'is_published', 'updated_at')
    list_filter = ('is_published',)
    search_fields = ('name', 'slug', 'website_url')
    list_editable = ('sort_order', 'is_published')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('sort_order', 'name')
    fieldsets = (
        (
            'Identity',
            {
                'fields': ('name', 'slug', 'website_url'),
                'description': 'Clients and partners shown on the homepage logo strip.',
            },
        ),
        (
            'Logo',
            {
                'fields': ('logo',),
                'description': (
                    'Upload the logo used on the homepage partner strip. '
                    'Static file paths are not supported — media upload only.'
                ),
            },
        ),
        (
            'Publishing',
            {'fields': ('sort_order', 'is_published', 'created_at', 'updated_at')},
        ),
    )


class ProjectAdminForm(forms.ModelForm):
    stack = NewlineListField(
        label='Tech stack',
        help_text=_optional('One technology per line, e.g. Django'),
    )
    services_delivered = NewlineListField(
        label='Services delivered',
        help_text=_optional('One service chip per line'),
    )
    challenge_points = NewlineListField(
        label='Challenge bullet points',
        help_text=_optional('One bullet per line'),
    )
    approach_points = NewlineListField(
        label='Approach bullet points',
        help_text=_optional('One bullet per line'),
    )
    deliverables = NewlineListField(
        label='Deliverables',
        help_text=_optional('One shipped item per line'),
    )
    impact = NewlineListField(
        label='Impact',
        help_text=_optional('One outcome bullet per line'),
    )
    phases = PairLinesField(
        left_key='title',
        right_key='body',
        label='Phases',
        help_text=_optional('One phase per line as Title | Body'),
    )
    showcase = PairLinesField(
        left_key='label',
        right_key='detail',
        label='Text showcase (no images)',
        help_text=_optional(
            'Optional text frames when there are no gallery images. One per line as Label | Detail'
        ),
    )

    class Meta:
        model = Project
        exclude = ('gallery', 'category', 'sort_order')
        labels = {
            'kind': 'Project type',
            'category_id': 'Category',
            'is_venture': 'Venture partnership',
            'is_featured': 'Featured on homepage',
            'featured_order': 'Featured order',
            'is_published': 'Published on site',
            'hero_image_path': 'Static hero image path',
            'hero_video_path': 'Static hero video path',
            'partnership_name': 'Partner name',
            'partnership_url': 'Partner link',
            'partnership_logo_path': 'Partner logo path',
            'demo_url': 'Demo URL',
            'live_url': 'Live site URL',
            'external_label': 'Link button label',
            'delivery_sla': 'Timeline',
            'architecture': 'Approach',
        }
        help_texts = {
            'kind': (
                'Client = commissioned work. Demo = Parogedo-built product sample '
                '(no fake client story).'
            ),
            'category_id': (
                'Used by the Work page filters. Pick one so filtering stays consistent.'
            ),
            'problem': 'Short problem statement shown on cards when needed.',
            'outcome': 'One-sentence result / summary for cards and detail hero.',
            'card_color': 'Fallback cover colour when no hero image, e.g. #0f172a.',
            'is_venture': (
                'Tick for venture / equity partnerships. Also makes the project appear '
                'under the Venture filter.'
            ),
            'is_featured': 'Include in homepage “Work we shipped” and featured lists.',
            'featured_order': 'Lower numbers appear first among featured projects.',
            'hero_image': _optional('Upload a cover image for cards and the detail page.'),
            'hero_image_path': _optional(
                'Fallback static path, e.g. img/work/project-slug.jpg'
            ),
            'hero_video': _optional('Optional cover video (mp4/webm).'),
            'hero_video_path': _optional('Fallback static video path under static/.'),
            'client': _optional(
                'The paying client for this project. This name is not shown as a partnership.'
            ),
            'partnership_name': _optional(
                'Collaborating company on this project. Shown as “In partnership with …”. '
                'Leave blank when Parogedo delivered the work alone. Do not enter the client name.'
            ),
            'partnership_url': _optional(
                'Makes the partner name clickable. Example: https://partner.co.ke'
            ),
            'partnership_logo_path': _optional(
                'Not shown on the site by default. Kept only for internal reference.'
            ),
            'demo_url': _optional(
                'For demo products: public URL visitors can try. Leave blank until live.'
            ),
            'live_url': _optional(
                'For client projects: public live website URL. Leave blank if none.'
            ),
            'external_label': _optional(
                'Button text override. Defaults to “Explore demo” or “View live site”.'
            ),
            'is_published': 'Unpublished projects stay in admin but are hidden on the site.',
        }
        widgets = {
            'card_color': forms.TextInput(attrs={'placeholder': '#0f172a'}),
            'category_id': forms.Select(),
            'demo_url': forms.URLInput(
                attrs={'placeholder': 'https://demo.parogedo.com/jobcard'}
            ),
            'live_url': forms.URLInput(
                attrs={'placeholder': 'https://client-site.co.ke'}
            ),
            'external_label': forms.TextInput(
                attrs={'placeholder': 'Explore demo'}
            ),
            'partnership_name': forms.TextInput(
                attrs={'placeholder': 'Partner company name'}
            ),
            'partnership_url': forms.URLInput(
                attrs={'placeholder': 'https://partner.co.ke'}
            ),
            'hero_image_path': forms.TextInput(
                attrs={'placeholder': 'img/work/example.jpg'}
            ),
            'industry': forms.TextInput(attrs={'placeholder': 'Restaurants & Hospitality'}),
            'location': forms.TextInput(attrs={'placeholder': 'Nairobi, Kenya'}),
            'delivery_sla': forms.TextInput(attrs={'placeholder': '6 weeks'}),
        }

    def clean(self):
        cleaned = super().clean()
        kind = cleaned.get('kind') or Project.Kind.CLIENT
        demo_url = (cleaned.get('demo_url') or '').strip()
        live_url = (cleaned.get('live_url') or '').strip()
        partner_name = (cleaned.get('partnership_name') or '').strip()
        partner_url = (cleaned.get('partnership_url') or '').strip()

        if kind == Project.Kind.DEMO and partner_name:
            self.add_error(
                'partnership_name',
                'Demo products should not list a partner company. Clear this or switch type to Client.',
            )
        if partner_url and not partner_name:
            self.add_error(
                'partnership_url',
                'Add a partner name before setting a partner link.',
            )
        if kind == Project.Kind.DEMO and live_url and not demo_url:
            cleaned['demo_url'] = live_url
        return cleaned


class ProjectGalleryImageInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1
    fields = ('preview', 'image', 'image_path', 'caption', 'sort_order')
    readonly_fields = ('preview',)
    ordering = ('sort_order', 'id')

    @admin.display(description='Preview')
    def preview(self, obj):
        url = ''
        if obj.image:
            url = obj.image.url
        elif obj.image_path:
            url = f'/static/{obj.image_path.lstrip("/")}'
        if not url:
            return '—'
        return format_html(
            '<img src="{}" alt="" style="max-width:96px;max-height:64px;object-fit:cover;'
            'border-radius:4px;background:#111;" />',
            url,
        )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    form = ProjectAdminForm
    inlines = (ProjectGalleryImageInline,)
    list_display = (
        'title',
        'kind_badge',
        'category_id',
        'is_venture',
        'is_featured',
        'link_status',
        'gallery_count',
        'is_published',
    )
    list_filter = (
        'kind',
        'category_id',
        'is_venture',
        'is_featured',
        'is_published',
    )
    search_fields = (
        'title',
        'slug',
        'problem',
        'outcome',
        'industry',
        'partnership_name',
    )
    list_editable = (
        'is_featured',
        'is_published',
    )
    prepopulated_fields = {'slug': ('title',)}
    autocomplete_fields = ('client',)
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-is_featured', '-updated_at', 'title')
    list_per_page = 25
    save_on_top = True
    actions = ('publish_selected', 'unpublish_selected', 'mark_as_demo', 'mark_as_client')

    fieldsets = (
        (
            'Basics',
            {
                'description': (
                    'Choose Client for commissioned work or Demo for Parogedo product samples. '
                    'Pick a category from the list so Work filters stay predictable.'
                ),
                'fields': (
                    'title',
                    'slug',
                    'kind',
                    'category_id',
                    'problem',
                    'outcome',
                    'card_color',
                ),
            },
        ),
        (
            'Links (demo vs live site)',
            {
                'description': (
                    'Demos use Demo URL. Client projects use Live site URL. '
                    'Buttons only appear when a URL is set.'
                ),
                'fields': ('demo_url', 'live_url', 'external_label'),
            },
        ),
        (
            'Client',
            {
                'description': (
                    'Optional. The client this project was delivered for. '
                    'Client names are not shown as “In partnership with”.'
                ),
                'fields': ('client',),
            },
        ),
        (
            'Partner company',
            {
                'description': (
                    'Optional. Use only when another company worked with Parogedo on this project. '
                    'This is separate from the client and from a venture. '
                    'Add a URL only if the partner name should be clickable.'
                ),
                'fields': (
                    'partnership_name',
                    'partnership_url',
                ),
            },
        ),
        (
            'Publishing & placement',
            {
                'fields': (
                    'is_venture',
                    'is_featured',
                    'featured_order',
                    'is_published',
                ),
            },
        ),
        (
            'Cover media',
            {
                'description': 'Upload a cover image/video, or point at an existing static file.',
                'fields': (
                    'hero_image',
                    'hero_image_path',
                    'hero_video',
                    'hero_video_path',
                ),
            },
        ),
        (
            'Project facts',
            {
                'fields': (
                    'industry',
                    'location',
                    'delivery_sla',
                    'stack',
                    'services_delivered',
                ),
            },
        ),
        (
            'Case study narrative',
            {
                'classes': ('collapse',),
                'description': (
                    'Use one item per line for lists. Gallery images are managed in the '
                    'Gallery images section below — upload each frame instead of pasting JSON.'
                ),
                'fields': (
                    'challenge',
                    'challenge_points',
                    'architecture',
                    'approach_points',
                    'phases',
                    'deliverables',
                    'impact',
                    'showcase',
                ),
            },
        ),
        (
            'Advanced / internal',
            {
                'classes': ('collapse',),
                'description': 'Partner logo path is optional and not required for the public site.',
                'fields': ('partnership_logo_path', 'created_at', 'updated_at'),
            },
        ),
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_gallery_count=Count('gallery_images'))

    @admin.display(description='Gallery', ordering='_gallery_count')
    def gallery_count(self, obj):
        return getattr(obj, '_gallery_count', obj.gallery_images.count())

    @admin.display(description='Type', ordering='kind')
    def kind_badge(self, obj):
        if obj.kind == Project.Kind.DEMO:
            return format_html('<strong style="color:#0f766e;">Demo</strong>')
        return 'Client'

    @admin.display(description='Public link')
    def link_status(self, obj):
        if obj.kind == Project.Kind.DEMO:
            return 'Demo URL set' if (obj.demo_url or '').strip() else 'No demo URL'
        return 'Live URL set' if (obj.live_url or '').strip() else 'No live URL'

    @admin.action(description='Publish selected projects')
    def publish_selected(self, request, queryset):
        updated = queryset.update(is_published=True)
        self.message_user(
            request,
            f'Published {updated} project(s).',
            messages.SUCCESS,
        )

    @admin.action(description='Unpublish selected projects')
    def unpublish_selected(self, request, queryset):
        updated = queryset.update(is_published=False)
        self.message_user(
            request,
            f'Unpublished {updated} project(s).',
            messages.WARNING,
        )

    @admin.action(description='Mark selected as demo products')
    def mark_as_demo(self, request, queryset):
        updated = queryset.update(kind=Project.Kind.DEMO)
        self.message_user(
            request,
            f'Marked {updated} project(s) as demo products.',
            messages.SUCCESS,
        )

    @admin.action(description='Mark selected as client projects')
    def mark_as_client(self, request, queryset):
        updated = queryset.update(kind=Project.Kind.CLIENT)
        self.message_user(
            request,
            f'Marked {updated} project(s) as client projects.',
            messages.SUCCESS,
        )

class JournalCategoryAdminForm(forms.ModelForm):
    class Meta:
        model = JournalCategory
        fields = '__all__'
        labels = {
            'label': 'Category name',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'label': 'Shown on journal filters and article cards.',
            'slug': 'URL-safe id used by journal filters. Auto-filled from the name.',
            'sort_order': 'Lower numbers appear first.',
            'is_published': 'Unpublished categories stay in admin but are hidden on the site.',
        }


@admin.register(JournalCategory)
class JournalCategoryAdmin(admin.ModelAdmin):
    form = JournalCategoryAdminForm
    list_display = ('label', 'slug', 'post_count', 'sort_order', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('label', 'slug')
    list_editable = ('sort_order', 'is_published')
    prepopulated_fields = {'slug': ('label',)}
    ordering = ('sort_order', 'label')
    fieldsets = (
        (
            None,
            {
                'description': (
                    'These are the journal filters. Create a category here, then tick it '
                    'on each article that should appear under that filter.'
                ),
                'fields': ('label', 'slug'),
            },
        ),
        (
            'Publishing',
            {'fields': ('sort_order', 'is_published')},
        ),
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.annotate(_post_count=Count('posts'))

    @admin.display(description='Articles', ordering='_post_count')
    def post_count(self, obj):
        return getattr(obj, '_post_count', obj.posts.count())


class JournalPostAdminForm(forms.ModelForm):
    class Meta:
        model = JournalPost
        exclude = ('sort_order',)
        labels = {
            'published_at': 'Publish date',
            'image_path': 'Static image path',
            'body': 'Article body (Markdown)',
            'is_featured': 'Featured',
            'is_published': 'Published on site',
        }
        help_texts = {
            'excerpt': 'Short summary for cards and meta description.',
            'body': (
                'Write in Markdown: headings, lists, links, and bold. '
                'Rendered to HTML on the site.'
            ),
            'image': _optional('Cover image for the journal card and article.'),
            'image_path': _optional(
                'Fallback static path, e.g. img/journal/my-article.jpg'
            ),
            'card_color': _optional('Fallback colour when no image, e.g. #1e3a8a.'),
            'categories': _optional('Pick one or more journal filters.'),
            'is_featured': (
                'Featured articles appear first within each category, then by newest date.'
            ),
            'is_published': 'Unpublished posts stay in admin but are hidden on the site.',
        }
        widgets = {
            'title': forms.TextInput(
                attrs={'placeholder': 'When a spreadsheet stops being enough'}
            ),
            'card_color': forms.TextInput(attrs={'placeholder': '#1e3a8a'}),
            'image_path': forms.TextInput(
                attrs={'placeholder': 'img/journal/example.jpg'}
            ),
            'excerpt': forms.Textarea(attrs={'rows': 3}),
            'body': forms.Textarea(attrs={'rows': 24}),
        }


@admin.register(JournalPost)
class JournalPostAdmin(admin.ModelAdmin):
    form = JournalPostAdminForm
    list_display = (
        'title',
        'category_labels',
        'published_at',
        'is_featured',
        'is_published',
        'updated_at',
    )
    list_filter = ('is_featured', 'is_published', 'categories', 'published_at')
    search_fields = ('title', 'slug', 'excerpt', 'body')
    list_editable = ('is_featured', 'is_published')
    filter_horizontal = ('categories',)
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-is_featured', '-published_at', 'title')
    date_hierarchy = 'published_at'
    save_on_top = True

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.prefetch_related('categories')

    @admin.display(description='Categories')
    def category_labels(self, obj):
        labels = [category.label for category in obj.categories.all()]
        return ', '.join(labels) if labels else '—'

    fieldsets = (
        (
            'Article',
            {
                'fields': (
                    'title',
                    'slug',
                    'published_at',
                    'excerpt',
                    'body',
                    'categories',
                ),
            },
        ),
        (
            'Cover media',
            {'fields': ('image', 'image_path', 'card_color')},
        ),
        (
            'Publishing',
            {
                'fields': (
                    'is_featured',
                    'is_published',
                    'created_at',
                    'updated_at',
                ),
            },
        ),
    )


class FaqItemAdminForm(forms.ModelForm):
    class Meta:
        model = FaqItem
        fields = '__all__'
        labels = {
            'scope': 'Shown on',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'scope': 'Site = homepage/contact FAQ. Venture = ventures page FAQ.',
            'question': 'Keep it short and conversational.',
            'answer': 'Plain text is fine. Keep answers clear and honest.',
            'sort_order': 'Lower numbers appear first within the same scope.',
        }
        widgets = {
            'question': forms.TextInput(
                attrs={'placeholder': 'Where are you based?'}
            ),
            'answer': forms.Textarea(attrs={'rows': 5}),
        }


@admin.register(FaqItem)
class FaqItemAdmin(admin.ModelAdmin):
    form = FaqItemAdminForm
    list_display = ('question', 'scope', 'sort_order', 'is_published')
    list_filter = ('scope', 'is_published')
    search_fields = ('question', 'answer')
    list_editable = ('sort_order', 'is_published')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('scope', 'sort_order', 'id')
    fieldsets = (
        (
            None,
            {
                'description': 'FAQs are loaded 8 at a time on the site, with Load more for the rest.',
                'fields': ('scope', 'question', 'answer'),
            },
        ),
        (
            'Publishing',
            {'fields': ('sort_order', 'is_published', 'created_at', 'updated_at')},
        ),
    )


class TestimonialAdminForm(forms.ModelForm):
    metrics = PairLinesField(
        left_key='value',
        right_key='label',
        label='Metrics',
        help_text=_optional('One metric per line as Value | Label, e.g. 1 | Project launched together'),
    )

    class Meta:
        model = Testimonial
        fields = '__all__'
        labels = {
            'name': 'Person name',
            'role': 'Role / title',
            'company': 'Company',
            'logo_path': 'Static company logo path',
            'avatar_path': 'Static avatar path',
            'project': 'Related project',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'quote': 'Short quote for the homepage testimonials carousel.',
            'initials': _optional('Used if no avatar is available, e.g. AO.'),
            'logo': _optional('Company mark shown with the quote.'),
            'logo_path': _optional('Fallback static path under static/.'),
            'avatar': _optional('Person photo. DiceBear avatar is used if empty.'),
            'avatar_path': _optional('Fallback static path under static/.'),
            'project': _optional('Links the quote to a case study card.'),
        }
        widgets = {
            'quote': forms.Textarea(attrs={'rows': 4}),
            'name': forms.TextInput(attrs={'placeholder': 'Amina Otieno'}),
            'role': forms.TextInput(attrs={'placeholder': 'Owner'}),
            'company': forms.TextInput(attrs={'placeholder': 'Bappy Pilau & Bhajia'}),
            'initials': forms.TextInput(attrs={'placeholder': 'AO'}),
            'logo_path': forms.TextInput(
                attrs={'placeholder': 'img/clients/example.png'}
            ),
        }


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    form = TestimonialAdminForm
    list_display = (
        'name',
        'company',
        'role',
        'project',
        'sort_order',
        'is_published',
    )
    list_filter = ('is_published',)
    search_fields = ('name', 'company', 'quote', 'role')
    list_editable = ('sort_order', 'is_published')
    autocomplete_fields = ('project',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (
            'Quote',
            {'fields': ('quote', 'name', 'role', 'company', 'initials', 'project')},
        ),
        (
            'Media',
            {'fields': ('avatar', 'avatar_path', 'logo', 'logo_path', 'metrics')},
        ),
        (
            'Publishing',
            {'fields': ('sort_order', 'is_published', 'created_at', 'updated_at')},
        ),
    )


@admin.register(ProjectInquiry)
class ProjectInquiryAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'company_name',
        'email',
        'inquiry_type',
        'investment_bracket',
        'timeline',
        'is_reviewed',
        'created_at',
    )
    list_filter = ('inquiry_type', 'is_reviewed', 'timeline', 'created_at')
    search_fields = ('full_name', 'company_name', 'email', 'phone', 'problem_scope')
    readonly_fields = ('created_at',)
    list_editable = ('is_reviewed',)
    date_hierarchy = 'created_at'


@admin.register(VentureApplication)
class VentureApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'startup_name',
        'full_name',
        'email',
        'stage',
        'time_commitment',
        'is_reviewed',
        'created_at',
    )
    list_filter = ('stage', 'time_commitment', 'is_reviewed', 'created_at')
    search_fields = (
        'startup_name',
        'full_name',
        'email',
        'phone',
        'industry',
        'problem',
    )
    readonly_fields = ('created_at',)
    list_editable = ('is_reviewed',)
    date_hierarchy = 'created_at'
