from django import forms
from django.contrib import admin, messages
from django.utils.html import format_html

from .models import (
    Client,
    FaqItem,
    JournalCategory,
    JournalPost,
    Project,
    ProjectInquiry,
    ServiceVertical,
    SitePageContent,
    Testimonial,
    VentureApplication,
)

admin.site.site_header = 'Parogedo'
admin.site.site_title = 'Parogedo'
admin.site.index_title = 'Manage site content'


def _optional(text):
    return f'{text} (optional)'


class ClientAdminForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'
        labels = {
            'name': 'Client / partner name',
            'website_url': 'Website URL',
            'logo_path': 'Static logo path',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'name': 'Shown in the logo strip and anywhere this partner is credited.',
            'slug': 'URL-safe id. Auto-filled from the name.',
            'logo': _optional('Upload a logo image. Prefer SVG/PNG with a transparent background.'),
            'logo_path': _optional(
                'Fallback if no upload: path under static/, e.g. img/clients/acme.png'
            ),
            'website_url': _optional('External site, e.g. https://client.co.ke'),
            'sort_order': 'Lower numbers appear first.',
            'is_published': 'Unpublished clients stay in admin but are hidden on the site.',
        }
        widgets = {
            'website_url': forms.URLInput(
                attrs={'placeholder': 'https://example.com'}
            ),
            'logo_path': forms.TextInput(
                attrs={'placeholder': 'img/clients/example.png'}
            ),
        }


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
                'fields': ('logo', 'logo_path'),
                'description': 'Upload a logo, or point to an existing static file. Logo is optional.',
            },
        ),
        (
            'Publishing',
            {'fields': ('sort_order', 'is_published', 'created_at', 'updated_at')},
        ),
    )


class ProjectAdminForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = '__all__'
        labels = {
            'kind': 'Project type',
            'category': 'Category label',
            'category_id': 'Category filter id',
            'is_venture': 'Venture partnership',
            'is_featured': 'Featured on homepage',
            'featured_order': 'Featured order',
            'sort_order': 'Display order',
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
            'services_delivered': 'Services delivered',
            'challenge_points': 'Challenge bullet points',
            'architecture': 'Approach',
            'approach_points': 'Approach bullet points',
        }
        help_texts = {
            'kind': (
                'Client = commissioned work. Demo = Parogedo-built product sample '
                '(no fake client story).'
            ),
            'category': 'Visible label, e.g. Websites, App Development, Business Software.',
            'category_id': 'Filter id used on /work/: web, apps, software, automation.',
            'problem': 'Short problem statement shown on cards when needed.',
            'outcome': 'One-sentence result / summary for cards and detail hero.',
            'card_color': 'Fallback cover colour when no hero image, e.g. #0f172a.',
            'is_venture': 'Tick if this was built under a venture / equity partnership.',
            'is_featured': 'Include in homepage “Work we shipped” and featured lists.',
            'featured_order': 'Lower numbers appear first among featured projects.',
            'hero_image': _optional('Upload a cover image for cards and the detail page.'),
            'hero_image_path': _optional(
                'Fallback static path, e.g. img/work/project-slug.jpg'
            ),
            'hero_video': _optional('Optional cover video (mp4/webm).'),
            'hero_video_path': _optional('Fallback static video path under static/.'),
            'client': _optional(
                'Link to a Clients & partners record. Used when no override partner name is set.'
            ),
            'partnership_name': _optional(
                'Name shown as “In partnership with …”. Leave blank for demos.'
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
            'stack': _optional('JSON list of tech names, e.g. ["Django", "HTMX"].'),
            'services_delivered': _optional('JSON list of service tags shown as chips.'),
            'challenge_points': _optional('JSON list of short bullet strings.'),
            'approach_points': _optional('JSON list of short bullet strings.'),
            'phases': _optional(
                'JSON list of objects: [{"title": "Week 1", "body": "…"}].'
            ),
            'deliverables': _optional('JSON list of shipped items (strings).'),
            'impact': _optional('JSON list of outcome bullets (strings).'),
            'gallery': _optional(
                'JSON list of {"image": "img/work/…", "caption": "…"}. Missing files are skipped.'
            ),
            'showcase': _optional(
                'JSON list of {"label": "…", "detail": "…"}. Used when gallery images are absent.'
            ),
            'is_published': 'Unpublished projects stay in admin but are hidden on the site.',
        }
        widgets = {
            'card_color': forms.TextInput(attrs={'placeholder': '#0f172a'}),
            'category': forms.TextInput(attrs={'placeholder': 'App Development'}),
            'category_id': forms.TextInput(attrs={'placeholder': 'apps'}),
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
                'Demo products should not list a client partnership. Clear this or switch type to Client.',
            )
        if partner_url and not partner_name and not cleaned.get('client'):
            self.add_error(
                'partnership_url',
                'Add a partner name (or select a client) before setting a partner link.',
            )
        if kind == Project.Kind.CLIENT and demo_url and not live_url:
            # Soft guidance via non-field message is awkward in clean; keep both allowed.
            pass
        if kind == Project.Kind.DEMO and live_url and not demo_url:
            cleaned['demo_url'] = live_url
        return cleaned


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    form = ProjectAdminForm
    list_display = (
        'title',
        'kind_badge',
        'category',
        'is_venture',
        'is_featured',
        'link_status',
        'sort_order',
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
        'sort_order',
        'is_published',
    )
    prepopulated_fields = {'slug': ('title',)}
    autocomplete_fields = ('client',)
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('sort_order', 'title')
    list_per_page = 25
    save_on_top = True
    actions = ('publish_selected', 'unpublish_selected', 'mark_as_demo', 'mark_as_client')

    fieldsets = (
        (
            'Basics',
            {
                'description': (
                    'Choose Client for commissioned work or Demo for Parogedo product samples. '
                    'Required fields are marked in bold.'
                ),
                'fields': (
                    'title',
                    'slug',
                    'kind',
                    'category',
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
            'Partnership',
            {
                'description': (
                    'Optional. Show a partner name on the project page. '
                    'Add a URL only if the name should be clickable. No logo required.'
                ),
                'fields': (
                    'client',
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
                    'sort_order',
                    'is_published',
                ),
            },
        ),
        (
            'Media',
            {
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
                'fields': (
                    'challenge',
                    'challenge_points',
                    'architecture',
                    'approach_points',
                    'phases',
                    'deliverables',
                    'impact',
                    'gallery',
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
            'slug': 'Filter id',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'label': 'Shown on journal cards and filters, e.g. Business.',
            'slug': 'Filter id used in URLs/filters, e.g. business.',
            'sort_order': 'Lower numbers appear first.',
        }
        widgets = {
            'label': forms.TextInput(attrs={'placeholder': 'Business'}),
            'slug': forms.TextInput(attrs={'placeholder': 'business'}),
        }


@admin.register(JournalCategory)
class JournalCategoryAdmin(admin.ModelAdmin):
    form = JournalCategoryAdminForm
    list_display = ('label', 'slug', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    search_fields = ('label', 'slug')
    prepopulated_fields = {'slug': ('label',)}


class JournalPostAdminForm(forms.ModelForm):
    class Meta:
        model = JournalPost
        fields = '__all__'
        labels = {
            'published_at': 'Publish date',
            'image_path': 'Static image path',
            'body': 'Article body (Markdown)',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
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
        'published_at',
        'sort_order',
        'is_published',
        'updated_at',
    )
    list_filter = ('is_published', 'categories', 'published_at')
    search_fields = ('title', 'slug', 'excerpt', 'body')
    list_editable = ('sort_order', 'is_published')
    filter_horizontal = ('categories',)
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'published_at'
    save_on_top = True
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
            {'fields': ('sort_order', 'is_published', 'created_at', 'updated_at')},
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
            'metrics': _optional(
                'JSON list like [{"value": "1", "label": "Project launched together"}].'
            ),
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


class ServiceVerticalAdminForm(forms.ModelForm):
    class Meta:
        model = ServiceVertical
        fields = '__all__'
        labels = {
            'title': 'Service name',
            'url_name': 'Route name',
            'starting_price': 'Starting price label',
            'image_path': 'Static image path',
            'scope_summary': 'Short scope summary',
            'detail': 'Service page content (JSON)',
            'is_published': 'Published on site',
            'sort_order': 'Display order',
        }
        help_texts = {
            'problem': 'Shown on homepage service cards and the services hub.',
            'starting_price': 'e.g. KSh 25,000 — shown as “From …”.',
            'url_name': (
                'Must match a site route, e.g. website:service_web_digital or '
                'website:service_app_development.'
            ),
            'tiers': _optional('JSON list of package names for quick reference.'),
            'detail': (
                'Full page payload: offerings, packages, addons, CTAs. '
                'Edit carefully — invalid JSON will not save.'
            ),
            'image': _optional('Optional illustration for cards.'),
            'image_path': _optional('Fallback static path, e.g. img/service-apps.svg.'),
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'App Development'}),
            'starting_price': forms.TextInput(attrs={'placeholder': 'KSh 180,000'}),
            'url_name': forms.TextInput(
                attrs={'placeholder': 'website:service_app_development'}
            ),
            'scope_summary': forms.TextInput(
                attrs={'placeholder': 'MVP apps, production mobile products…'}
            ),
            'image_path': forms.TextInput(
                attrs={'placeholder': 'img/service-apps.svg'}
            ),
            'problem': forms.Textarea(attrs={'rows': 4}),
            'detail': forms.Textarea(attrs={'rows': 18}),
        }


@admin.register(ServiceVertical)
class ServiceVerticalAdmin(admin.ModelAdmin):
    form = ServiceVerticalAdminForm
    list_display = (
        'title',
        'url_name',
        'starting_price',
        'sort_order',
        'is_published',
    )
    list_filter = ('is_published',)
    search_fields = ('title', 'url_name', 'problem', 'scope_summary')
    list_editable = ('sort_order', 'is_published')
    readonly_fields = ('created_at', 'updated_at')
    save_on_top = True
    fieldsets = (
        (
            'Service card',
            {
                'description': 'These power the homepage grid and /services/ hub.',
                'fields': (
                    'title',
                    'problem',
                    'starting_price',
                    'url_name',
                    'scope_summary',
                    'tiers',
                ),
            },
        ),
        (
            'Media',
            {'fields': ('image', 'image_path')},
        ),
        (
            'Detail page JSON',
            {
                'classes': ('collapse',),
                'fields': ('detail',),
            },
        ),
        (
            'Publishing',
            {'fields': ('sort_order', 'is_published', 'created_at', 'updated_at')},
        ),
    )


@admin.register(SitePageContent)
class SitePageContentAdmin(admin.ModelAdmin):
    list_display = ('key', 'label', 'updated_at')
    search_fields = ('key', 'label')
    readonly_fields = ('updated_at',)
    fieldsets = (
        (
            None,
            {
                'description': (
                    'Shared page blobs (about, venture copy, retainers, filters). '
                    'Prefer dedicated models above for day-to-day content.'
                ),
                'fields': ('key', 'label', 'data', 'updated_at'),
            },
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
