from django import forms
from django.core.exceptions import ValidationError

from .models import ProjectInquiry, VentureApplication

MAX_DECK_BYTES = 10 * 1024 * 1024
ALLOWED_DECK_EXTENSIONS = {'.pdf', '.ppt', '.pptx'}

SERVICE_CHOICES = [
    ('web', 'Websites'),
    ('apps', 'App Development'),
    ('software', 'Business Software'),
    ('automation', 'AI Automation'),
    ('advisory', 'Not Sure / Advisory Needed'),
]

INVESTMENT_CHOICES = [
    ('', 'Select a budget range'),
    ('25k-50k', 'KSh 25k–50k'),
    ('50k-100k', 'KSh 50k–100k'),
    ('100k-200k', 'KSh 100k–200k'),
    ('200k-400k', 'KSh 200k–400k'),
    ('400k+', 'KSh 400k+'),
]


class BaseInquiryForm(forms.ModelForm):
    class Meta:
        model = ProjectInquiry
        fields = [
            'full_name',
            'company_name',
            'email',
            'phone',
            'problem_scope',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Full name',
                'autocomplete': 'name',
            }),
            'company_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Business / company name',
                'autocomplete': 'organization',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'Work email',
                'autocomplete': 'email',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Phone / WhatsApp number',
                'autocomplete': 'tel',
            }),
            'problem_scope': forms.Textarea(attrs={
                'class': 'form-input min-h-[8rem] resize-y',
                'rows': 5,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'full_name' in self.fields:
            self.fields['full_name'].label = 'Full name'
            self.fields['full_name'].error_messages.update({
                'required': 'Please enter your name.',
            })
        if 'company_name' in self.fields:
            self.fields['company_name'].label = 'Business / company name'
            self.fields['company_name'].required = False
            self.fields['company_name'].error_messages.update({
                'required': 'Please enter your business or company name.',
            })
        if 'email' in self.fields:
            self.fields['email'].label = 'Work email'
            self.fields['email'].error_messages.update({
                'required': 'Please enter your email address.',
                'invalid': 'Enter a valid email address.',
            })
        if 'phone' in self.fields:
            self.fields['phone'].label = 'Phone / WhatsApp'
            self.fields['phone'].required = False
            self.fields['phone'].error_messages.update({
                'required': 'Please enter a phone or WhatsApp number.',
            })
        if 'problem_scope' in self.fields:
            self.fields['problem_scope'].error_messages.update({
                'required': 'Please tell us a bit about what you need.',
            })


class QuickMessageForm(BaseInquiryForm):
    class Meta(BaseInquiryForm.Meta):
        fields = ['full_name', 'email', 'phone', 'problem_scope']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['full_name'].label = 'Name'
        self.fields['email'].label = 'Email'
        self.fields['phone'].label = 'Phone'
        self.fields['problem_scope'].label = 'How can we help?'
        self.fields['full_name'].widget.attrs.update({
            'placeholder': 'Name',
            'autocomplete': 'name',
        })
        self.fields['email'].widget.attrs.update({
            'placeholder': 'Email',
            'autocomplete': 'email',
        })
        self.fields['phone'].widget = forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Phone',
            'autocomplete': 'tel',
        })
        self.fields['problem_scope'].widget.attrs.update({
            'placeholder': 'Tell us about your project',
            'rows': 5,
        })

    def save(self, commit=True):
        inquiry = super().save(commit=False)
        inquiry.inquiry_type = ProjectInquiry.InquiryType.QUICK
        if commit:
            inquiry.save()
        return inquiry


class ProjectBriefForm(BaseInquiryForm):
    services = forms.MultipleChoiceField(
        choices=SERVICE_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'sr-only'}),
        label='Service discipline',
    )
    investment_bracket = forms.ChoiceField(
        choices=INVESTMENT_CHOICES,
        label='Investment bracket',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    timeline = forms.ChoiceField(
        choices=ProjectInquiry.Timeline.choices,
        label='Target timeline',
        widget=forms.RadioSelect(attrs={'class': 'timeline-radio'}),
    )

    class Meta(BaseInquiryForm.Meta):
        fields = BaseInquiryForm.Meta.fields + [
            'investment_bracket',
            'timeline',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['services'].label = 'What do you need?'
        self.fields['investment_bracket'].label = 'Budget range'
        self.fields['timeline'].label = 'When do you need it?'
        self.fields['problem_scope'].label = 'What do you need help with?'
        self.fields['problem_scope'].widget.attrs['placeholder'] = (
            'e.g. a new website, mobile app, business software, or AI automation…'
        )
        self.fields['company_name'].required = True
        self.fields['phone'].required = True

    def save(self, commit=True):
        inquiry = super().save(commit=False)
        inquiry.inquiry_type = ProjectInquiry.InquiryType.BRIEF
        inquiry.services = self.cleaned_data.get('services', [])
        inquiry.investment_bracket = self.cleaned_data.get('investment_bracket', '')
        inquiry.timeline = self.cleaned_data.get('timeline', '')
        if commit:
            inquiry.save()
        return inquiry


class VentureApplicationForm(forms.ModelForm):
    consent_acknowledged = forms.BooleanField(
        required=True,
        label=(
            'I understand that submitting this application does not create a partnership '
            'or obligation to provide services.'
        ),
        widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
    )

    class Meta:
        model = VentureApplication
        fields = [
            'full_name',
            'email',
            'phone',
            'location',
            'startup_name',
            'industry',
            'stage',
            'problem',
            'who_has_problem',
            'proposed_solution',
            'intended_customers',
            'revenue_idea',
            'founder_role',
            'time_commitment',
            'why_partner',
            'pitch_deck',
            'consent_acknowledged',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Full name',
                'autocomplete': 'name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'Email',
                'autocomplete': 'email',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Phone / WhatsApp',
                'autocomplete': 'tel',
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'City, country',
            }),
            'startup_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Startup or proposed business name',
            }),
            'industry': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Industry or sector',
            }),
            'stage': forms.RadioSelect(attrs={'class': 'timeline-radio'}),
            'problem': forms.Textarea(attrs={
                'class': 'form-input min-h-[6rem] resize-y',
                'rows': 4,
                'placeholder': 'What problem are you trying to solve?',
            }),
            'who_has_problem': forms.Textarea(attrs={
                'class': 'form-input min-h-[5rem] resize-y',
                'rows': 3,
                'placeholder': 'Who experiences this problem?',
            }),
            'proposed_solution': forms.Textarea(attrs={
                'class': 'form-input min-h-[5rem] resize-y',
                'rows': 3,
                'placeholder': 'What is your proposed solution?',
            }),
            'intended_customers': forms.Textarea(attrs={
                'class': 'form-input min-h-[5rem] resize-y',
                'rows': 3,
                'placeholder': 'Who are your intended customers?',
            }),
            'revenue_idea': forms.Textarea(attrs={
                'class': 'form-input min-h-[5rem] resize-y',
                'rows': 3,
                'placeholder': 'How do you intend to generate revenue?',
            }),
            'founder_role': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. Founder / CEO, domain lead',
            }),
            'time_commitment': forms.RadioSelect(attrs={'class': 'timeline-radio'}),
            'why_partner': forms.Textarea(attrs={
                'class': 'form-input min-h-[5rem] resize-y',
                'rows': 3,
                'placeholder': 'Why partner with Parogedo?',
            }),
            'pitch_deck': forms.ClearableFileInput(attrs={
                'class': 'form-input',
                'accept': '.pdf,.ppt,.pptx,application/pdf',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        labels = {
            'full_name': 'Full name',
            'email': 'Email',
            'phone': 'Phone / WhatsApp',
            'location': 'Location',
            'startup_name': 'Startup or proposed business name',
            'industry': 'Industry or sector',
            'stage': 'Current stage',
            'problem': 'What problem are you trying to solve?',
            'who_has_problem': 'Who experiences this problem?',
            'proposed_solution': 'What is your proposed solution?',
            'intended_customers': 'Who are your intended customers?',
            'revenue_idea': 'How do you intend to generate revenue?',
            'founder_role': 'Your role in the business',
            'time_commitment': 'How much time can you commit?',
            'why_partner': 'Why do you want to partner with us?',
            'pitch_deck': 'Pitch deck or supporting PDF (optional, max 10MB)',
        }
        for name, label in labels.items():
            if name in self.fields:
                self.fields[name].label = label
                self.fields[name].error_messages.setdefault(
                    'required',
                    f'Please complete: {label}.',
                )
        self.fields['email'].error_messages.update({
            'invalid': 'Enter a valid email address.',
        })
        self.fields['pitch_deck'].required = False
        self.fields['consent_acknowledged'].error_messages.update({
            'required': 'Please confirm you understand before submitting.',
        })

    def clean_pitch_deck(self):
        deck = self.cleaned_data.get('pitch_deck')
        if not deck:
            return deck
        if deck.size > MAX_DECK_BYTES:
            raise ValidationError('File must be 10MB or smaller.')
        name = (deck.name or '').lower()
        if not any(name.endswith(ext) for ext in ALLOWED_DECK_EXTENSIONS):
            raise ValidationError('Upload a PDF or PowerPoint file.')
        return deck
