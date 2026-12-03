"""Static content for the marketing site (v1)."""

from pathlib import Path

import markdown

_STATIC_ROOT = Path(__file__).resolve().parent.parent / 'static'


def _static_media(path):
    """Return path under static/ only when the file exists; else None (black placeholder)."""
    if not path:
        return None
    return path if (_STATIC_ROOT / path).is_file() else None


# Homepage client / partner logos for the logo carousel.
CLIENT_LOGOS = [
    {
        'name': 'Bappy Pilau & Bhajia',
        'image': 'img/clients/bappy-pilau.webp',
    },
    {
        'name': 'Elimu House',
        'image': 'img/clients/elimu-house.webp',
    },
]

SERVICE_VERTICALS = [
    {
        'title': 'Websites',
        'problem': (
            'Custom modern websites, responsive web apps, and landing pages — '
            'for businesses that need a fast, high-converting online presence.'
        ),
        'starting_price': 'KSh 25,000',
        'url_name': 'website:service_web_digital',
        'image': 'img/service-websites.svg',
        'scope_summary': 'Launchpad sites, Growth & CMS builds, and e-commerce / portals.',
        'tiers': ['Launchpad (Starter)', 'Growth & CMS', 'E-Commerce / Portal'],
    },
    {
        'title': 'App Development',
        'problem': (
            'Native and cross-platform mobile apps — '
            'for teams that need field tools, customer apps, or internal workflows on phone and tablet.'
        ),
        'starting_price': 'KSh 90,000',
        'url_name': 'website:service_app_development',
        'image': 'img/service-apps.svg',
        'scope_summary': 'Companion / MVP apps, transactional apps, and full-scale platforms.',
        'tiers': ['Companion / MVP App', 'Transactional App', 'Full-Scale Platform'],
    },
    {
        'title': 'Business Software',
        'problem': (
            'Custom business software and database backends — '
            'for teams that want stock, sales, staff, and reporting to run in one place.'
        ),
        'starting_price': 'KSh 85,000',
        'url_name': 'website:service_business_software',
        'image': 'img/service-software.svg',
        'scope_summary': 'Operations Core, SME Business Suite, and custom platform / SaaS builds.',
        'tiers': ['Operations Core', 'SME Business Suite', 'Custom Platform / SaaS'],
    },
    {
        'title': 'AI Automation',
        'problem': (
            'Automated AI workflows, assistants, and document pipelines — '
            'for businesses that want to cut repetitive work without adding headcount.'
        ),
        'starting_price': 'KSh 25,000',
        'url_name': 'website:service_ai_automation',
        'image': 'img/service-automation.svg',
        'scope_summary': 'Single workflows, AI support agents, and operations AI suites.',
        'tiers': ['Single Workflow Sprint', 'AI Support & Lead Agent', 'Operations AI Suite'],
    },
]

WORK_FILTERS = [
    {'id': 'all', 'label': 'All'},
    {'id': 'web', 'label': 'Websites'},
    {'id': 'apps', 'label': 'Apps'},
    {'id': 'software', 'label': 'Software'},
    {'id': 'venture', 'label': 'Venture'},
]

CASE_STUDIES = [
    {
        'slug': 'coastal-grill-ordering-hub',
        'title': 'Coastal Grill Ordering Hub',
        'category': 'Websites',
        'category_id': 'web',
        'problem': 'Phone-only orders and lost tickets during peak dinner service.',
        'outcome': (
            'A Mombasa grill replaced phone chaos with digital orders, kitchen routing, '
            'and M-Pesa confirmation — so peak Friday nights stop losing tickets and payments.'
        ),
        'card_color': '#1e3a8a',
        'hero_video': 'video/work/coastal-grill-ordering-hub.mp4',
        'hero_image': 'img/work/coastal-grill-ordering-hub.jpg',
        'partnership': {
            'name': 'Bappy Pilau & Bhajia',
            'logo': 'img/clients/bappy-pilau.webp',
        },
        'stack': ['Django', 'HTMX', 'PostgreSQL', 'Safaricom Daraja', 'Redis'],
        'industry': 'Restaurants & Hospitality',
        'location': 'Nyali, Mombasa',
        'services_delivered': [
            'Custom Web Application',
            'M-Pesa STK Integration',
            'Kitchen operations board',
        ],
        'delivery_sla': '6 weeks',
        'challenge': (
            'Coastal Grill is a busy Nyali spot known for seafood and Friday night crowds. '
            'Before the build, every dinner order came in by phone. Two hosts shared a counter '
            'notepad and a WhatsApp group with the kitchen. When the line got loud, tickets were '
            'misread, payments were “confirmed” by screenshot, and nobody could say which order '
            'was next without shouting across the pass.'
        ),
        'challenge_points': [
            'Peak service (Fri–Sat 7–10pm) routinely lost or duplicated handwritten tickets',
            'M-Pesa payments were checked manually in the host’s phone after the fact',
            'Kitchen had no shared queue — cooks asked hosts which plate was next',
            'Managers could not resolve “I paid but never got food” disputes with a clear trail',
            'Changing the menu meant reprinting paper sheets and updating three WhatsApp statuses',
        ],
        'architecture': (
            'We did not replace the restaurant with a delivery marketplace. We replaced the fragile '
            'middle: capture, pay, and release to the kitchen. Guests order from a phone-friendly '
            'web app (table or pickup). Django writes each order to PostgreSQL. Safaricom Daraja '
            'STK Push collects payment; IPN confirms before the kitchen ticket appears. HTMX keeps '
            'the staff board live without a heavy SPA the floor team would ignore.'
        ),
        'approach_points': [
            'One ledger for orders and payments — no parallel WhatsApp “truth”',
            'Kitchen only sees paid (or explicitly waived) tickets',
            'Roles for host, kitchen, and owner — not everyone edits the menu',
            'Ship the dinner rush path first; loyalty and delivery waited for later',
        ],
        'phases': [
            {
                'title': 'Weeks 1 to 2: Map the rush',
                'body': (
                    'We sat Friday service, timed phone calls, and listed every failure mode. '
                    'Scope locked to dine-in table orders, pickup, STK pay, and a kitchen board.'
                ),
            },
            {
                'title': 'Weeks 3 to 4: Build the spine',
                'body': (
                    'Menu, cart, checkout, Daraja sandbox, and staff board. Kitchen staff trained '
                    'on a spare tablet during afternoon prep — not during Saturday peak.'
                ),
            },
            {
                'title': 'Weeks 5 to 6: Soft launch and harden',
                'body': (
                    'Weekday soft launch, then one monitored Friday. Fixed edge cases (failed STK, '
                    'partial payments, 86’d items) and handed over accounts under the restaurant’s name.'
                ),
            },
        ],
        'deliverables': [
            'Guest menu and checkout for table service or pickup, tuned for mobile on restaurant Wi-Fi',
            'Kitchen operations board with status transitions (new → preparing → ready → served)',
            'M-Pesa STK Push, IPN validation, and a payment reconciliation log tied to order IDs',
            'Host/admin tools for menu items, modifiers, 86’d dishes, and daily sales summaries',
            'Role-based access so kitchen cannot edit prices and hosts cannot void without a reason',
            'Handover pack: repo, hosting, Daraja credentials, and a short runbook for shift leads',
        ],
        'impact': [
            'Handwritten tickets dropped out of Friday–Saturday peak within two weekends of go-live',
            'Payment confirmation moved from “check my phone” to under ~15 seconds after STK accept',
            'Managers gained searchable order and payment history for walk-up disputes',
            'Menu changes (sold out, price tweak) became a two-minute admin task instead of a reprint',
        ],
        'gallery': [
            {
                'image': 'img/work/coastal-grill/kitchen-board.jpg',
                'caption': 'Kitchen board — paid orders with station notes and status taps.',
            },
            {
                'image': 'img/work/coastal-grill/payment-ledger.jpg',
                'caption': 'Payment ledger — STK references matched to order totals.',
            },
            {
                'image': 'img/work/coastal-grill/menu-admin.jpg',
                'caption': 'Menu admin — toggle availability without calling a developer.',
            },
            {
                'image': 'img/work/coastal-grill/guest-checkout.jpg',
                'caption': 'Guest checkout — table or pickup on mobile Wi-Fi.',
            },
            {
                'image': 'img/work/coastal-grill/daily-summary.jpg',
                'caption': 'Daily summary — orders, M-Pesa settles, and voids.',
            },
            {
                'image': 'img/work/coastal-grill/host-floor.jpg',
                'caption': 'Host floor view — open tables and payment state at a glance.',
            },
        ],
    },
    {
        'slug': 'jobcard-mobile',
        'title': 'JobCard Mobile',
        'category': 'App Development',
        'category_id': 'apps',
        'kind': 'demo',
        'problem': (
            'Field teams still close jobs on paper — photos, notes, and sign-off never land in one place.'
        ),
        'outcome': (
            'A Parogedo demo product: a mobile job-card app for logging visits, attaching photos, '
            'and capturing client sign-off before the team leaves site.'
        ),
        'card_color': '#0f766e',
        'hero_image': None,
        'demo_url': '',
        'stack': ['React Native', 'Expo', 'Django', 'PostgreSQL', 'S3-compatible storage'],
        'industry': 'Field operations',
        'services_delivered': [
            'Cross-platform mobile app',
            'Offline-friendly job cards',
            'Photo evidence and sign-off',
        ],
        'delivery_sla': 'Demo product',
        'challenge': (
            'Many small operators still close field jobs on WhatsApp threads and paper forms. '
            'Photos get lost, sign-off is a scribble on a carbon copy, and the office only learns '
            'what happened when someone types it up later — if they remember.'
        ),
        'challenge_points': [
            'Visit notes and photos live in personal phone galleries and chat threads',
            'Client sign-off is hard to prove when disputes appear days later',
            'Office staff rebuild job history manually from incomplete messages',
            'Supervisors cannot see which jobs are open, blocked, or complete in real time',
        ],
        'architecture': (
            'JobCard Mobile is a Parogedo-built demo product, not a commissioned client project. '
            'It shows how we scope a field app: authenticated technicians, job cards with status, '
            'on-device photo capture, and a simple sign-off step that locks the record. '
            'A lightweight Django API stores jobs and media; the mobile client is built for phone-first use.'
        ),
        'approach_points': [
            'Ship the close-out path first — open job, add notes/photos, capture sign-off',
            'Keep the UI readable outdoors: large taps, short forms, clear status',
            'Treat the demo as a product sample visitors can explore when a public link is live',
            'No invented client story — this is our own solution sample',
        ],
        'phases': [
            {
                'title': 'Product slice',
                'body': (
                    'Defined the smallest useful loop: assign a job, work it on site, close with evidence.'
                ),
            },
            {
                'title': 'Mobile build',
                'body': (
                    'React Native screens for queue, job detail, media capture, and sign-off, '
                    'backed by a Django API and object storage for photos.'
                ),
            },
            {
                'title': 'Demo hardening',
                'body': (
                    'Seeded sample jobs, tightened empty and offline states, and prepared a public '
                    'demo path for visitors when the hosted sample is published.'
                ),
            },
        ],
        'deliverables': [
            'Technician job queue with open, in-progress, and completed states',
            'Job detail with notes, timestamps, and photo attachments',
            'Client sign-off capture that locks the completed card',
            'API and storage for jobs and media suitable for a production handoff later',
        ],
        'impact': [
            'Shows a complete field close-out flow without relying on chat archaeology',
            'Gives prospects a concrete sample of how we build mobile products',
            'Keeps the portfolio honest — labelled as a demo product, not a client case study',
        ],
        'showcase': [
            {'label': 'Job queue', 'detail': 'Today’s cards with clear status chips.'},
            {'label': 'On-site capture', 'detail': 'Notes and photos attached before leave-site.'},
            {'label': 'Sign-off', 'detail': 'Client confirmation that locks the completed job.'},
        ],
    },
    {
        'slug': 'wholesale-stock-ledger',
        'title': 'Wholesale Stock Ledger',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Multi-clerk stock counts living in disconnected Excel sheets.',
        'outcome': 'Unified stock-in / stock-out system with role permissions and PDF invoices.',
        'card_color': '#3b82f6',
        'stack': ['Django', 'React', 'PostgreSQL', 'PDF Export'],
        'industry': 'Retail & Wholesale',
        'services_delivered': ['Business Professional', 'Dynamic PDF Generation'],
        'delivery_sla': '7 weeks',
        'challenge': (
            'A Nairobi wholesaler tracked inventory across three Excel workbooks maintained by '
            'different clerks. Stock figures disagreed daily, invoice PDFs were assembled by hand, '
            'and managers could not see who changed a quantity or when.'
        ),
        'architecture': (
            'We engineered a browser-based operations system with role-based access (Admin, Clerk, '
            'Viewer), a normalized product and movement schema in PostgreSQL, and a React interface '
            'for fast search and filtering. Stock movements are immutable ledger events; invoices '
            'render from the same transaction data.'
        ),
        'deliverables': [
            'Product catalogue with SKU search and low-stock thresholds',
            'Stock-in / stock-out workflows with clerk attribution',
            'Role permissions and audit log of quantity changes',
            'Branded PDF invoices and CSV export for accounting',
        ],
        'impact': [
            'Removed overnight spreadsheet reconciliation between clerks',
            'Cut invoice preparation from ~12 minutes to under 1 minute per sale',
            'Gave ownership a single headquarters view of on-hand stock',
        ],
        'showcase': [
            {'label': 'Stock movements', 'detail': 'Immutable ledger rows with clerk and timestamp.'},
            {'label': 'KPI dashboard', 'detail': 'On-hand value, low-stock SKUs, and daily sales.'},
            {'label': 'Invoice PDF', 'detail': 'Branded output generated from confirmed sales.'},
        ],
    },
    {
        'slug': 'academy-lead-router',
        'title': 'Academy Lead Router',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Admissions inquiries sitting unanswered overnight on WhatsApp.',
        'outcome': 'After-hours WhatsApp qualification with CRM logging and morning follow-up queues.',
        'card_color': '#1e40af',
        'partnership': {
            'name': 'Elimu House',
            'logo': 'img/clients/elimu-house.webp',
        },
        'stack': ['n8n', 'WhatsApp API', 'PostgreSQL', 'RAG'],
        'industry': 'Schools & Academies',
        'services_delivered': ['Business Automation', 'WhatsApp AI Assistant', 'RAG Knowledge Engine'],
        'delivery_sla': '3 weeks',
        'challenge': (
            'An academy received most parent inquiries on WhatsApp after office hours. Messages '
            'piled up unanswered, fee and programme FAQs were repeated manually, and admissions '
            'staff started each morning reconstructing conversations from chat history.'
        ),
        'architecture': (
            'We built a multi-step automation: Meta WhatsApp Cloud API intake, an n8n workflow for '
            'qualification questions, a small RAG layer over programme and fee documents for accurate '
            'answers, and PostgreSQL storage of every lead with status for the morning queue. '
            'Human handoff triggers when the parent requests a counsellor.'
        ),
        'deliverables': [
            'WhatsApp conversational intake with programme qualification branches',
            'RAG responses grounded in approved academy documents',
            'Lead database with status, transcript summary, and assignee',
            'Morning digest to admissions with high-intent leads surfaced first',
        ],
        'impact': [
            'First response time after hours reduced from hours to under 10 seconds',
            'Admissions staff start the day with a prioritized follow-up list',
            'Repeated fee and timetable questions answered without waking staff',
        ],
        'showcase': [
            {'label': 'WhatsApp flow', 'detail': 'Qualification paths for primary vs. secondary programmes.'},
            {'label': 'Lead queue', 'detail': 'Status board for new, qualified, and handed-off inquiries.'},
            {'label': 'Knowledge hits', 'detail': 'Retrieved fee and calendar passages with source labels.'},
        ],
    },
    {
        'slug': 'clinic-booking-desk',
        'title': 'Clinic Booking Desk',
        'category': 'Websites',
        'category_id': 'web',
        'problem': 'Reception double-booking appointments over phone and WhatsApp.',
        'outcome': 'Shared calendar with SMS reminders and M-Pesa deposit holds.',
        'card_color': '#2563eb',
        'stack': ['Django', 'HTMX', 'M-Pesa', 'SMS'],
        'industry': 'Healthcare',
        'services_delivered': ['Custom Web Application', 'Payment Gateway Integration'],
        'delivery_sla': '5 weeks',
        'challenge': 'A busy clinic booked patients by phone and WhatsApp. Two receptionists often double-booked the same slot, and no-shows filled mornings.',
        'architecture': 'A shared booking calendar with deposit holds via M-Pesa and automated SMS reminders before each visit.',
        'deliverables': [
            'Public booking page with doctor and slot selection',
            'Reception calendar with conflict prevention',
            'M-Pesa deposit hold and confirmation',
            'SMS reminder 24 hours before appointment',
        ],
        'impact': [
            'Double-bookings dropped to near zero',
            'No-show rate fell after deposit + reminder flow',
            'Reception spent less time juggling chat threads',
        ],
        'showcase': [
            {'label': 'Booking page', 'detail': 'Patients pick doctor, day, and slot.'},
            {'label': 'Reception board', 'detail': 'Day view with confirmed vs held bookings.'},
            {'label': 'Reminders', 'detail': 'Queued SMS with appointment details.'},
        ],
    },
    {
        'slug': 'fleet-dispatch-board',
        'title': 'Fleet Dispatch Board',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Drivers assigned by memory and WhatsApp voice notes.',
        'outcome': 'Live dispatch board with route status and client ETAs.',
        'card_color': '#60a5fa',
        'stack': ['Django', 'React', 'PostgreSQL', 'Maps'],
        'industry': 'Logistics',
        'services_delivered': ['Business Professional', 'WhatsApp Business Alerts'],
        'delivery_sla': '8 weeks',
        'challenge': 'A delivery company assigned vans over voice notes. Clients called constantly for ETAs and managers had no single view of who was free.',
        'architecture': 'A dispatch board with driver status, job cards, and WhatsApp ETA updates tied to each route.',
        'deliverables': [
            'Dispatch board for open, assigned, and delivered jobs',
            'Driver mobile status updates',
            'Client WhatsApp ETA messages',
            'Daily delivery summary export',
        ],
        'impact': [
            'Dispatchers stopped relying on memory for van assignment',
            'Client “where is my order” calls dropped sharply',
            'End-of-day reports generated without spreadsheet cleanup',
        ],
        'showcase': [
            {'label': 'Dispatch board', 'detail': 'Jobs dragged to available drivers.'},
            {'label': 'Driver status', 'detail': 'En route, arrived, and delivered states.'},
            {'label': 'ETA alerts', 'detail': 'Auto WhatsApp updates to clients.'},
        ],
    },
    {
        'slug': 'hotel-guest-concierge',
        'title': 'Hotel Guest Concierge',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Front desk repeating the same amenity questions all night.',
        'outcome': 'WhatsApp concierge for FAQs with handoff to night staff.',
        'card_color': '#1e40af',
        'stack': ['n8n', 'WhatsApp API', 'RAG'],
        'industry': 'Hospitality',
        'services_delivered': ['AI Starter', 'WhatsApp AI Assistant'],
        'delivery_sla': '2 weeks',
        'challenge': 'Night desk staff answered the same questions about Wi-Fi, breakfast, and checkout while juggling check-ins.',
        'architecture': 'A WhatsApp assistant grounded in the hotel handbook, with human handoff for complaints and bookings.',
        'deliverables': [
            'WhatsApp FAQ bot trained on hotel policies',
            'Handoff to night manager for edge cases',
            'Log of common questions for ops review',
        ],
        'impact': [
            'Routine questions answered without waking the desk',
            'Staff focused on arrivals and issues that need a person',
            'Handbook answers stayed consistent across shifts',
        ],
        'showcase': [
            {'label': 'Guest chat', 'detail': 'Common amenity answers in seconds.'},
            {'label': 'Handoff', 'detail': 'Escalation card for the night manager.'},
            {'label': 'Question log', 'detail': 'Weekly themes for ops improvements.'},
        ],
    },
    {
        'slug': 'salon-membership-portal',
        'title': 'Salon Membership Portal',
        'category': 'Websites',
        'category_id': 'web',
        'problem': 'Loyalty punches tracked in a paper booklet that went missing.',
        'outcome': 'Member portal with visit history and package balances.',
        'card_color': '#1e3a8a',
        'stack': ['Django', 'HTMX', 'PostgreSQL'],
        'industry': 'Beauty & Wellness',
        'services_delivered': ['Custom Web Application'],
        'delivery_sla': '4 weeks',
        'challenge': 'A salon tracked membership punches on paper cards. Lost cards meant free sessions and heated front-desk arguments.',
        'architecture': 'A simple member login with package balances, visit history, and staff redemption screens.',
        'deliverables': [
            'Member login and package balance view',
            'Staff redemption flow at checkout',
            'Visit history and remaining sessions',
        ],
        'impact': [
            'No more lost punch cards',
            'Members could check balances without calling',
            'Staff redeemed sessions in seconds',
        ],
        'showcase': [
            {'label': 'Member home', 'detail': 'Packages and remaining visits.'},
            {'label': 'Redeem', 'detail': 'Staff checkout against a membership.'},
            {'label': 'History', 'detail': 'Past visits with stylist notes.'},
        ],
    },
    {
        'slug': 'pharmacy-stock-watch',
        'title': 'Pharmacy Stock Watch',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Expiry dates caught too late on shelf walks.',
        'outcome': 'Batch tracking with expiry alerts and supplier reorders.',
        'card_color': '#3b82f6',
        'stack': ['Django', 'PostgreSQL', 'PDF Export'],
        'industry': 'Retail Pharmacy',
        'services_delivered': ['Business Starter', 'Dynamic PDF Generation'],
        'delivery_sla': '5 weeks',
        'challenge': 'Pharmacists found expired stock during shelf walks. Reorders were guessed from memory.',
        'architecture': 'Batch-level inventory with expiry alerts and a simple reorder list for suppliers.',
        'deliverables': [
            'Batch and expiry register',
            'Low-stock and near-expiry alerts',
            'Supplier reorder PDF',
        ],
        'impact': [
            'Near-expiry items surfaced weeks earlier',
            'Reorders based on real on-hand batches',
            'Less write-off waste at month end',
        ],
        'showcase': [
            {'label': 'Batch list', 'detail': 'Lots sorted by expiry date.'},
            {'label': 'Alerts', 'detail': 'Items due within 30 days.'},
            {'label': 'Reorder PDF', 'detail': 'Supplier-ready purchase list.'},
        ],
    },
    {
        'slug': 'church-giving-ledger',
        'title': 'Church Giving Ledger',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Tithe records scattered across M-Pesa SMS and notebooks.',
        'outcome': 'Giving ledger with member statements and weekly summaries.',
        'card_color': '#2563eb',
        'stack': ['Django', 'M-Pesa', 'PostgreSQL', 'PDF Export'],
        'industry': 'Faith & Community',
        'services_delivered': ['Business Starter', 'M-Pesa STK Integration'],
        'delivery_sla': '4 weeks',
        'challenge': 'Treasurers reconciled M-Pesa SMS against handwritten books every Sunday evening.',
        'architecture': 'A giving ledger that imports M-Pesa confirmations and produces member statements.',
        'deliverables': [
            'Member giving profiles',
            'M-Pesa confirmation matching',
            'Weekly summary and annual statements',
        ],
        'impact': [
            'Sunday reconciliation finished in minutes',
            'Members received clear yearly statements',
            'Fewer disputes over missing gifts',
        ],
        'showcase': [
            {'label': 'Ledger', 'detail': 'Matched M-Pesa rows by member.'},
            {'label': 'Weekly summary', 'detail': 'Totals by fund and service.'},
            {'label': 'Statements', 'detail': 'PDF for each member family.'},
        ],
    },
    {
        'slug': 'agency-proposal-desk',
        'title': 'Agency Proposal Desk',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Proposals rewritten from scratch for every pitch.',
        'outcome': 'Scoped proposal drafts from a rate card and brief form.',
        'card_color': '#60a5fa',
        'stack': ['n8n', 'Django', 'PDF Export'],
        'industry': 'Professional Services',
        'services_delivered': ['Business Automation', 'AI Document Processing'],
        'delivery_sla': '3 weeks',
        'challenge': 'A creative agency rebuilt every proposal manually. Pricing drifted and turnaround lagged.',
        'architecture': 'A brief form that fills a proposal template from a locked rate card, then exports PDF.',
        'deliverables': [
            'Internal brief intake form',
            'Rate-card driven proposal draft',
            'PDF export for client send',
        ],
        'impact': [
            'First draft ready the same day as the brief',
            'Pricing stayed consistent with the rate card',
            'Partners reviewed instead of rewriting from zero',
        ],
        'showcase': [
            {'label': 'Brief form', 'detail': 'Scope, timeline, and package picks.'},
            {'label': 'Draft', 'detail': 'Auto-filled sections ready to edit.'},
            {'label': 'PDF', 'detail': 'Client-ready export.'},
        ],
    },
    {
        'slug': 'estate-visitor-pass',
        'title': 'Estate Visitor Pass',
        'category': 'Websites',
        'category_id': 'web',
        'problem': 'Gate guards logging visitors in a paper book.',
        'outcome': 'Digital visitor passes with resident approval links.',
        'card_color': '#1e40af',
        'stack': ['Django', 'HTMX', 'SMS'],
        'industry': 'Property Management',
        'services_delivered': ['Custom Web Application', 'Transactional SMS Gateway'],
        'delivery_sla': '5 weeks',
        'challenge': 'Guards wrote every visitor name in a book. Residents complained about surprise guests and slow entry.',
        'architecture': 'Residents pre-approve visitors by link; guards scan or search a digital pass list.',
        'deliverables': [
            'Resident invite and approve flow',
            'Guard check-in screen',
            'SMS pass code for visitors',
        ],
        'impact': [
            'Gate entry faster with fewer arguments',
            'Residents controlled who was expected',
            'Audit trail replaced the paper book',
        ],
        'showcase': [
            {'label': 'Resident invite', 'detail': 'Approve a guest for a time window.'},
            {'label': 'Guard desk', 'detail': 'Search and check in arrivals.'},
            {'label': 'Pass SMS', 'detail': 'Code sent to the visitor phone.'},
        ],
    },
    {
        'slug': 'farm-coop-payments',
        'title': 'Farm Co-op Payments',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Produce payouts calculated late on shared spreadsheets.',
        'outcome': 'Delivery weigh-ins with automatic member payout sheets.',
        'card_color': '#1e3a8a',
        'stack': ['Django', 'PostgreSQL', 'PDF Export'],
        'industry': 'Agriculture',
        'services_delivered': ['Business Professional'],
        'delivery_sla': '6 weeks',
        'challenge': 'A co-op weighed produce on paper and paid members days later after spreadsheet math.',
        'architecture': 'Weigh-in capture feeds member accounts and generates payout sheets for the treasurer.',
        'deliverables': [
            'Weigh-in and grade capture',
            'Member delivery history',
            'Payout sheet PDF for the week',
        ],
        'impact': [
            'Payouts calculated the same day as weigh-in close',
            'Members could see their delivery history',
            'Treasurer stopped rebuilding the spreadsheet weekly',
        ],
        'showcase': [
            {'label': 'Weigh-in', 'detail': 'Capture weight, grade, and member.'},
            {'label': 'Member view', 'detail': 'Season-to-date deliveries.'},
            {'label': 'Payout sheet', 'detail': 'Weekly totals for cash-out.'},
        ],
    },
    {
        'slug': 'support-ticket-triage',
        'title': 'Support Ticket Triage',
        'category': 'Business Software',
        'category_id': 'software',
        'problem': 'Support inbox mixing billing, bugs, and sales leads.',
        'outcome': 'Auto-tagged tickets routed to the right queue.',
        'card_color': '#3b82f6',
        'stack': ['n8n', 'WhatsApp API', 'PostgreSQL'],
        'industry': 'SaaS Support',
        'services_delivered': ['Business Automation'],
        'delivery_sla': '2 weeks',
        'challenge': 'One shared inbox mixed billing questions, bug reports, and sales chats. Urgent bugs waited behind invoice asks.',
        'architecture': 'Inbound messages classified and routed to billing, engineering, or sales queues with priority tags.',
        'deliverables': [
            'Inbox classifier for common intents',
            'Queue boards per team',
            'Priority flag for outages',
        ],
        'impact': [
            'Bugs reached engineering without billing delay',
            'Sales leads no longer sat in support backlog',
            'Agents worked from clear queues',
        ],
        'showcase': [
            {'label': 'Classifier', 'detail': 'Intent tags on each inbound message.'},
            {'label': 'Queues', 'detail': 'Billing, bugs, and sales boards.'},
            {'label': 'Priority', 'detail': 'Outage tickets surfaced first.'},
        ],
    },
    {
        'slug': 'market-stall-pos',
        'title': 'Market Stall POS',
        'category': 'Websites',
        'category_id': 'web',
        'problem': 'Cash sales with no stock link and no day-end report.',
        'outcome': 'Phone-friendly POS with stock deduct and day close.',
        'card_color': '#2563eb',
        'stack': ['Django', 'HTMX', 'M-Pesa'],
        'industry': 'Retail',
        'services_delivered': ['Custom Web Application', 'M-Pesa STK Integration'],
        'delivery_sla': '4 weeks',
        'challenge': 'A market trader took cash and M-Pesa with no link to stock. Day-end was a calculator and a notebook.',
        'architecture': 'A phone POS that deducts stock on sale and closes the day with a totals report.',
        'deliverables': [
            'Mobile sale screen',
            'Stock deduct on confirmed sale',
            'Day-close totals with M-Pesa and cash',
        ],
        'impact': [
            'Stock stayed aligned with sales',
            'Day-end closed without a notebook',
            'M-Pesa and cash split clearly',
        ],
        'showcase': [
            {'label': 'Sale screen', 'detail': 'Tap products and take payment.'},
            {'label': 'Stock', 'detail': 'On-hand updates after each sale.'},
            {'label': 'Day close', 'detail': 'Cash vs M-Pesa totals.'},
        ],
    },
    {
        'slug': 'shamba-market-mvp',
        'title': 'Shamba Market MVP',
        'category': 'Business Software',
        'category_id': 'software',
        'venture': True,
        'problem': 'A founder with deep farm-supply knowledge but no product team to ship a buyer marketplace.',
        'outcome': (
            'Venture partnership MVP: supplier listings, order requests, and M-Pesa confirmation '
            'so early buyers could trade without WhatsApp chaos.'
        ),
        'card_color': '#1e3a8a',
        'stack': ['Django', 'HTMX', 'PostgreSQL', 'M-Pesa'],
        'industry': 'Agriculture & Trade',
        'location': 'Nairobi',
        'services_delivered': ['Venture partnership build', 'MVP marketplace', 'M-Pesa confirmation'],
        'delivery_sla': '10 weeks',
        'challenge': (
            'The founder knew the farm-input trade and already had supplier relationships, but every '
            'order still moved on WhatsApp threads. Buyers could not see stock, payments were hard to '
            'reconcile, and there was no technical co-founder to turn the idea into a product.'
        ),
        'challenge_points': [
            'Orders lived in personal chats with no shared ledger',
            'Suppliers could not publish availability in one place',
            'No budget for a full cash build of a marketplace',
            'Founder needed a technical partner with ownership in the outcome',
        ],
        'architecture': (
            'Under a venture partnership we scoped a thin MVP: supplier profiles, product listings, '
            'buyer order requests, and M-Pesa confirmation hooks. Equity and roles were written before '
            'build. The founder owned go-to-market; we owned product and engineering through launch.'
        ),
        'approach_points': [
            'Written partnership terms before any development',
            'MVP limited to listings, orders, and payment confirmation',
            'Founder led supplier onboarding and buyer conversations',
            'Milestones with acceptance before the next build slice',
        ],
        'deliverables': [
            'Supplier listing and product catalogue',
            'Buyer order request flow with status tracking',
            'M-Pesa confirmation logging for early trades',
            'Admin view for suppliers, orders, and payment state',
        ],
        'impact': [
            'First live trades moved off WhatsApp into the product',
            'Founder could demo a working marketplace to new suppliers',
            'Partnership stayed scoped: MVP shipped, longer work under separate terms',
        ],
        'showcase': [
            {'label': 'Listings', 'detail': 'Supplier products with availability and unit pricing.'},
            {'label': 'Orders', 'detail': 'Buyer requests with clear status for both sides.'},
            {'label': 'Payments', 'detail': 'M-Pesa confirmations tied to order records.'},
        ],
    },
    {
        'slug': 'route-ledger-venture',
        'title': 'Route Ledger Launch',
        'category': 'Business Software',
        'category_id': 'software',
        'venture': True,
        'problem': 'A logistics founder running multi-stop deliveries on spreadsheets and phone calls.',
        'outcome': (
            'Equity partnership MVP for dispatch boards, driver check-ins, and client ETAs '
            'so the first routes could run without a paper trail.'
        ),
        'card_color': '#2563eb',
        'stack': ['Django', 'React', 'PostgreSQL', 'WhatsApp'],
        'industry': 'Logistics',
        'location': 'Nairobi Metro',
        'services_delivered': ['Venture partnership build', 'Dispatch MVP', 'ETA alerts'],
        'delivery_sla': '12 weeks',
        'challenge': (
            'The founder had customers and drivers, but planning lived in Excel and WhatsApp. '
            'Clients called for ETAs, drivers missed stops, and there was no product owner who could '
            'build the system while the founder sold routes.'
        ),
        'challenge_points': [
            'Route plans rewritten every morning in spreadsheets',
            'No shared view of which stops were done',
            'Client ETA answers came from phone tag with drivers',
            'Cash for a full custom platform was not available up front',
        ],
        'architecture': (
            'As venture partners we built a dispatch MVP: route boards, driver check-ins, and '
            'WhatsApp ETA alerts. Scope and equity were agreed in writing. The founder kept '
            'customer and driver relationships; we delivered the product spine to launch.'
        ),
        'approach_points': [
            'Partnership agreement before code',
            'MVP focused on board, check-in, and ETA only',
            'Founder owned operations and driver onboarding',
            'Clear milestones from empty board to first live routes',
        ],
        'deliverables': [
            'Dispatch board with stops and driver assignment',
            'Driver check-in flow for completed stops',
            'WhatsApp ETA alerts to selected clients',
            'Basic admin for routes, drivers, and day status',
        ],
        'impact': [
            'First paid routes ran from the board instead of a spreadsheet',
            'Client ETA questions dropped once alerts were live',
            'Founder could sell capacity with a working product, not a pitch deck alone',
        ],
        'showcase': [
            {'label': 'Dispatch board', 'detail': 'Stops, drivers, and day status in one view.'},
            {'label': 'Check-ins', 'detail': 'Drivers mark stops done without calling the office.'},
            {'label': 'ETA alerts', 'detail': 'WhatsApp updates for key client stops.'},
        ],
    },
    {
        'slug': 'clinic-queue-venture',
        'title': 'Clinic Queue Partner Build',
        'category': 'Websites',
        'category_id': 'web',
        'venture': True,
        'problem': 'A clinic founder with demand for bookings but no technical partner to ship the product.',
        'outcome': (
            'Venture-built booking desk with deposits and SMS reminders so patients stop '
            'double-booking the front desk.'
        ),
        'card_color': '#1e40af',
        'stack': ['Django', 'HTMX', 'M-Pesa', 'SMS'],
        'industry': 'Healthcare',
        'location': 'Nairobi',
        'services_delivered': ['Venture partnership build', 'Booking MVP', 'Deposit holds'],
        'delivery_sla': '9 weeks',
        'challenge': (
            'Reception juggled phone and WhatsApp bookings with double entries. The founder wanted '
            'a real booking product but could not fund a full agency engagement up front, and needed '
            'a partner who would stay through launch.'
        ),
        'challenge_points': [
            'Double bookings from parallel phone and chat channels',
            'No deposit hold before appointment day',
            'Reminders were manual and often missed',
            'Technical build capacity was the missing piece, not the clinic idea',
        ],
        'architecture': (
            'Under venture terms we shipped a booking MVP: shared calendar, M-Pesa deposit holds, '
            'and SMS reminders. The founder led clinic operations and patient relationships; '
            'we owned product planning through go-live.'
        ),
        'approach_points': [
            'Equity and scope written before development',
            'MVP limited to calendar, deposit, and reminders',
            'Founder owned front-desk adoption',
            'Launch milestone with acceptance before extras',
        ],
        'deliverables': [
            'Shared appointment calendar for reception',
            'M-Pesa deposit hold before confirmation',
            'SMS reminders ahead of visits',
            'Simple admin for slots, deposits, and no-shows',
        ],
        'impact': [
            'Double bookings fell once the calendar became the source of truth',
            'Deposits reduced same-day no-shows',
            'Founder could grow patient load with a system already in their hands',
        ],
        'showcase': [
            {'label': 'Calendar', 'detail': 'Reception books without overlapping slots.'},
            {'label': 'Deposits', 'detail': 'M-Pesa holds before the visit is locked.'},
            {'label': 'Reminders', 'detail': 'SMS ahead of appointments.'},
        ],
    },

]

_FEATURED_SLUGS = [
    'coastal-grill-ordering-hub',
    'shamba-market-mvp',
    'wholesale-stock-ledger',
    'route-ledger-venture',
]


def get_case_study(slug: str):
    for study in CASE_STUDIES:
        if study['slug'] == slug:
            resolved = dict(study)
            resolved['hero_video'] = _static_media(resolved.get('hero_video'))
            resolved['hero_image'] = _static_media(
                resolved.get('hero_image') or resolved.get('image')
            )

            raw_gallery = resolved.get('gallery')
            if raw_gallery is None:
                raw_gallery = [
                    {
                        'image': item.get('image'),
                        'caption': item.get('caption')
                        or item.get('detail')
                        or item.get('label')
                        or '',
                    }
                    for item in (resolved.get('showcase') or [])
                ]

            resolved['gallery'] = [
                {
                    'image': _static_media(item.get('image')),
                    'caption': (
                        item.get('caption')
                        or item.get('detail')
                        or item.get('label')
                        or ''
                    ),
                }
                for item in raw_gallery
            ]
            # Drop empty gallery frames so the detail page stays clean.
            resolved['gallery'] = [
                item for item in resolved['gallery'] if item.get('image')
            ]

            kind = (resolved.get('kind') or resolved.get('project_kind') or 'client')
            kind = str(kind).strip().lower()
            if kind not in {'client', 'demo'}:
                kind = 'client'
            resolved['kind'] = kind
            resolved['is_demo'] = kind == 'demo'

            external_url = (
                resolved.get('demo_url')
                or resolved.get('live_url')
                or resolved.get('external_url')
                or ''
            )
            external_url = str(external_url).strip()
            resolved['external_url'] = external_url or None
            if resolved['external_url']:
                resolved['external_label'] = (
                    resolved.get('external_label')
                    or ('Explore demo' if resolved['is_demo'] else 'View live site')
                )
            else:
                resolved.pop('external_label', None)

            # Demo products never carry client partnership claims.
            if resolved['is_demo']:
                resolved.pop('partnership', None)
            else:
                partnership = resolved.get('partnership')
                if partnership:
                    partner = dict(partnership)
                    partner_name = str(partner.get('name') or '').strip()
                    partner_url = str(partner.get('url') or partner.get('link') or '').strip()
                    if partner_name:
                        resolved['partnership'] = {
                            'name': partner_name,
                            'url': partner_url or None,
                        }
                    else:
                        resolved.pop('partnership', None)
                else:
                    resolved.pop('partnership', None)

            return resolved
    return None


def get_related_case_studies(slug, limit=3):
    """Up to `limit` other projects, preferring the same category."""
    current = get_case_study(slug)
    if current is None:
        return []

    others = [
        study
        for study in (get_case_study(item['slug']) for item in CASE_STUDIES)
        if study and study['slug'] != slug
    ]
    same = [s for s in others if s.get('category_id') == current.get('category_id')]
    rest = [s for s in others if s.get('category_id') != current.get('category_id')]
    return (same + rest)[:limit]


FEATURED_WORK = [
    study
    for slug in _FEATURED_SLUGS
    if (study := get_case_study(slug)) is not None
]

LIFECYCLE_STEPS = [
    {
        'number': '01',
        'title': 'Listen',
        'description': 'We learn what you sell, how you work today, and where presence, ops, or automation is falling short.',
    },
    {
        'number': '02',
        'title': 'Plan',
        'description': 'Scope, deliverables, and timeline are written down and agreed before work starts.',
    },
    {
        'number': '03',
        'title': 'Design',
        'description': 'We shape the site, system, or workflow around real use — not decoration nobody keeps.',
    },
    {
        'number': '04',
        'title': 'Build',
        'description': 'We produce the work end to end — website, software, or automation — as one clear package.',
    },
    {
        'number': '05',
        'title': 'Review',
        'description': 'You check the work against the agreed scope — flows, files, and finishes included.',
    },
    {
        'number': '06',
        'title': 'Launch',
        'description': 'You go live with access and assets in your hands, plus clear handoff for what comes next.',
    },
]

TESTIMONIALS = [
    {
        'quote': (
            'Peak hour used to mean lost tickets and angry calls. '
            'Now every order lands in the kitchen the moment the customer pays.'
        ),
        'name': 'Amina Otieno',
        'role': 'Owner',
        'company': 'Bappy Pilau & Bhajia',
        'logo': 'img/clients/bappy-pilau.webp',
        'initials': 'AO',
        'project_slug': 'coastal-grill-ordering-hub',
        'metrics': [
            {'value': '1', 'label': 'Project launched together'},
            {'value': '6+', 'suffix': 'mo', 'label': 'Of ongoing partnership'},
        ],
    },
    {
        'quote': (
            'We needed a clear digital home for the school. '
            'Parogedo delivered a site parents actually use — and we can update without calling anyone.'
        ),
        'name': 'Grace Wanjiku',
        'role': 'Administrator',
        'company': 'Elimu House',
        'logo': 'img/clients/elimu-house.webp',
        'initials': 'GW',
        'project_slug': 'academy-lead-router',
        'metrics': [
            {'value': '1', 'label': 'Project launched together'},
            {'value': '1+', 'suffix': 'yr', 'label': 'Of ongoing partnership'},
        ],
    },
    {
        'quote': (
            'Parogedo did not hand us a mystery system. We knew the plan, '
            'saw every milestone, and went live with access already in our hands.'
        ),
        'name': 'Daniel Mwangi',
        'role': 'Managing Director',
        'company': 'Harbor Logistics',
        'logo': '',
        'initials': 'DM',
        'project_slug': 'fleet-dispatch-board',
        'metrics': [
            {'value': '2', 'label': 'Projects launched together'},
            {'value': '1+', 'suffix': 'yr', 'label': 'Of ongoing partnership'},
        ],
    },
]

INDUSTRIES = [
    {
        'id': 'restaurants',
        'label': 'Restaurants & Hospitality',
        'applications': [
            {
                'title': 'Ordering & table coordination',
                'detail': 'Menu-driven order capture with kitchen routing and payment confirmation.',
            },
            {
                'title': 'Reservation calendars',
                'detail': 'Booking windows, guest notifications, and no-show tracking.',
            },
            {
                'title': 'Supplier & stock control',
                'detail': 'Ingredient usage linked to sales so stockouts are visible early.',
            },
        ],
    },
    {
        'id': 'retail',
        'label': 'Retail & Wholesale',
        'applications': [
            {
                'title': 'Inventory registers',
                'detail': 'Stock-in / stock-out with role-based clerks and searchable history.',
            },
            {
                'title': 'Sales & invoicing',
                'detail': 'Customer records, branded invoices, and M-Pesa reconciliation logs.',
            },
            {
                'title': 'Multi-branch reporting',
                'detail': 'Branch-filtered data with consolidated headquarters views.',
            },
        ],
    },
    {
        'id': 'schools',
        'label': 'Schools & Academies',
        'applications': [
            {
                'title': 'Admissions pipelines',
                'detail': 'Inquiry intake, qualification routing, and follow-up reminders.',
            },
            {
                'title': 'Parent portals',
                'detail': 'Fee status, notices, and document access without spreadsheet chasing.',
            },
            {
                'title': 'Knowledge assistants',
                'detail': 'FAQ bots trained on school policies for after-hours responses.',
            },
        ],
    },
    {
        'id': 'professional',
        'label': 'Professional Services',
        'applications': [
            {
                'title': 'Client intake systems',
                'detail': 'Structured briefs that replace vague email threads.',
            },
            {
                'title': 'Project trackers',
                'detail': 'Milestone status, deliverable logs, and internal approvals.',
            },
            {
                'title': 'Quote & proposal automation',
                'detail': 'Generate consistent proposals from scoped templates and rate cards.',
            },
        ],
    },
]

# —— Service vertical pages —— #

WEB_DIGITAL_SERVICE = {
    'headline': 'Websites built to turn visitors into real enquiries.',
    'subheadline': (
        'Landing pages, business sites, and portals for teams that need a fast presence '
        'with local integrations and modular growth.'
    ),
    'offerings': [
        {
            'title': 'Launchpad sites',
            'text': 'Mobile-first starter sites with lead capture, WhatsApp click-to-chat, and basic SEO.',
        },
        {
            'title': 'Growth & CMS',
            'text': 'Larger branded sites with a custom admin for blogs, listings, staff, or events.',
        },
        {
            'title': 'E-commerce / portals',
            'text': 'Catalogs, carts, M-Pesa Daraja STK Push, and order dashboards for selling online.',
        },
        {
            'title': 'Integrations',
            'text': 'WhatsApp, M-Pesa, SMS, analytics, and forms wired into the build when needed.',
        },
    ],
    'packages_heading': 'Pick the package that fits where you are.',
    'packages': [
        {
            'name': 'Launchpad (Starter)',
            'price': 'From KSh 25,000',
            'target': 'Teams that need a clear first web presence',
            'pages': 'Up to 5 pages',
            'features': [
                'Mobile-first custom UI',
                'WhatsApp click-to-chat',
                'Lead / contact form',
                'Basic on-page SEO',
                'SSL setup',
                '14-day post-launch support',
            ],
        },
        {
            'name': 'Growth & CMS',
            'price': 'From KSh 55,000',
            'target': 'Businesses that need more pages and self-serve content',
            'pages': 'Up to 12 pages',
            'features': [
                'Custom admin dashboard (blogs, listings, staff, or events)',
                'Speed optimization',
                'Google Analytics',
                '30-day support',
            ],
            'featured': True,
        },
        {
            'name': 'E-Commerce / Portal',
            'price': 'From KSh 95,000',
            'target': 'Catalogs, carts, and order workflows with payments',
            'pages': 'Scoped product / service catalog',
            'features': [
                'Full product / service catalog and cart',
                'M-Pesa Daraja STK Push & card checkout',
                'Automated order receipts (Email / SMS)',
                'Inventory / order dashboard',
            ],
        },
    ],
    'exclusions_title': 'Standard terms & pass-through costs',
    'exclusions': [
        'Payment schedule: 50% deposit to kick off, 30% on staging / demo approval, 20% before production launch and handover',
        'Domain registration (.co.ke / .com) — client-owned',
        'Hosting subscriptions and care plans — billed separately',
        'Africa’s Talking SMS units, Meta WhatsApp Cloud API conversation fees, and external AI API usage tokens — billed to your accounts',
        'Founding client credit: 15% off the initial build for a verified testimonial, logo placement, and brief case study',
    ],
    'exclusions_note': (
        'All prices are in Kenyan Shillings (KSh). Built for transparent scoping, local integrations '
        '(M-Pesa / Daraja, SMS, WhatsApp), and modular growth. Direct third-party costs stay in your accounts.'
    ),
    'cta_title': 'Need a presence that actually converts?',
    'cta_text': 'Tell us what you sell and who you serve — we’ll map it to Launchpad, Growth & CMS, or an e-commerce / portal build.',
    'cta_label': 'Start a website project',
    'addons': [
        {'name': 'Web AI Chatbot', 'scope': 'Site widget trained on your business knowledge', 'price': 'KSh 25,000'},
        {'name': 'WhatsApp AI Assistant', 'scope': 'Conversational AI via Meta Cloud API / BSP', 'price': 'KSh 20,000'},
        {'name': 'Additional Automation Flow', 'scope': 'One end-to-end workflow with conditions (e.g. lead capture to CRM / Sheets)', 'price': 'KSh 15,000'},
        {'name': 'Admin Dashboard', 'scope': 'Custom logs, usage, and error views for your team', 'price': 'KSh 30,000'},
    ],
}

BUSINESS_SOFTWARE_SERVICE = {
    'headline': 'Business software that runs stock, sales, and staff.',
    'subheadline': (
        'Custom operational systems, ERPs, and portals so your team works in one place — '
        'with local payments, SMS, and modular growth.'
    ),
    'offerings': [
        {
            'title': 'Operations Core',
            'text': 'Single-department systems such as invoicing, clinic intake, or stock tracking.',
        },
        {
            'title': 'SME Business Suite',
            'text': 'Multi-module CRM, inventory, billing, and staff permissions in one backend.',
        },
        {
            'title': 'Custom platform / SaaS',
            'text': 'Multi-tenant architecture, advanced roles, and third-party accounting / eTIMS / ERP hooks.',
        },
        {
            'title': 'Integrations',
            'text': 'M-Pesa reconciliation, SMS alerts, PDFs, and APIs wired into the same system.',
        },
    ],
    'packages_heading': 'From a focused system to a full platform.',
    'packages': [
        {
            'name': 'Operations Core',
            'price': 'From KSh 85,000',
            'target': 'Single-department web systems',
            'features': [
                'Invoicing + automated M-Pesa reconciliation, clinic intake, or stock tracker',
                'Up to 3 user roles',
                'PDF / CSV exports',
            ],
        },
        {
            'name': 'SME Business Suite',
            'price': 'From KSh 180,000',
            'target': 'Multi-module systems for growing teams',
            'features': [
                'CRM + Inventory + Billing + Staff Permissions',
                'M-Pesa & SMS alerts',
                'Automated reports',
                'Team onboarding',
            ],
            'featured': True,
        },
        {
            'name': 'Custom Platform / SaaS',
            'price': 'From KSh 350,000+',
            'target': 'Multi-tenant and integration-heavy platforms',
            'features': [
                'Multi-tenant architecture',
                'Advanced role-based access',
                'Third-party API integrations (accounting / eTIMS / ERPs)',
                'Staging environment',
                '60-day priority support',
            ],
        },
    ],
    'boundary_title': 'We scope by what you need, not buzzwords',
    'boundary_body': (
        'A single-department Operations Core stays focused. '
        'An SME Business Suite covers CRM, inventory, billing, and permissions together. '
        'Custom Platform / SaaS is for multi-tenant builds and deep third-party integrations. '
        'We write the boundaries down before build starts so modules, roles, and integrations are not guessed mid-project.'
    ),
    'policy_title': 'Standard terms & ownership',
    'policy_body': (
        'Payment: 50% deposit, 30% on staging approval, 20% before launch. '
        'Code, database, and production access stay with you; hosting and care are billed separately. '
        'SMS, WhatsApp, and AI usage stay on your accounts. '
        'Founding clients who share a testimonial, logo, and brief case study get 15% off the initial build.'
    ),
    'cta_title': 'Ready to replace the spreadsheet maze?',
    'cta_text': 'Share how stock, sales, or staff work today — we’ll map Operations Core, SME Business Suite, or a custom platform.',
    'cta_label': 'Start a software project',
    'addons': [
        {'name': 'AI Document Processing', 'scope': 'Parse PDFs / receipts into structured records', 'price': 'KSh 30,000'},
        {'name': 'Knowledge Search Engine', 'scope': 'Document upload and semantic search for your team', 'price': 'KSh 40,000'},
        {'name': 'Admin Dashboard', 'scope': 'Logs, usage, and error views for your team', 'price': 'KSh 30,000'},
        {'name': 'Additional Automation Flow', 'scope': 'One end-to-end workflow with conditions', 'price': 'KSh 15,000'},
        {'name': 'WhatsApp AI Assistant', 'scope': 'Conversational AI via Meta Cloud API / BSP', 'price': 'KSh 20,000'},
    ],
}

APP_DEVELOPMENT_SERVICE = {
    'headline': 'Mobile apps built for how work happens on the ground.',
    'subheadline': (
        'Android and iOS apps for field teams, customers, and internal workflows — '
        'with payments, tracking, and cloud deployment scoped to the job.'
    ),
    'offerings': [
        {
            'title': 'Companion / MVP apps',
            'text': 'Cross-platform first releases with auth, push, and a basic API connection.',
        },
        {
            'title': 'Transactional apps',
            'text': 'Android & iOS builds with REST backends, M-Pesa STK Push, and live tracking.',
        },
        {
            'title': 'Full-scale platforms',
            'text': 'Multi-role apps with GPS / chat, wallet logic, and scalable cloud deployment.',
        },
        {
            'title': 'API and backend pairing',
            'text': 'Apps backed by clear APIs so office systems and mobile stay on the same data.',
        },
    ],
    'packages_heading': 'From a focused MVP to a multi-platform product.',
    'packages': [
        {
            'name': 'Companion / MVP App',
            'price': 'From KSh 90,000',
            'target': 'First mobile release for Android (iOS optional)',
            'features': [
                'Cross-platform build (Android Play Store release; iOS optional)',
                'Up to 6 screens',
                'User authentication',
                'Push notifications',
                'Basic API connection',
            ],
        },
        {
            'name': 'Transactional App',
            'price': 'From KSh 175,000',
            'target': 'Payments, profiles, and live order / booking flows',
            'features': [
                'Android & iOS builds',
                'Custom REST backend + web admin panel',
                'M-Pesa STK Push payments',
                'User profiles',
                'Live order / booking tracking',
            ],
            'featured': True,
        },
        {
            'name': 'Full-Scale Platform',
            'price': 'From KSh 320,000+',
            'target': 'Multi-role products with realtime features',
            'features': [
                'Multi-role apps (e.g. Customer + Rider / Vendor)',
                'Real-time GPS / maps or live chat',
                'Wallet / payout logic',
                'Scalable cloud deployment',
            ],
        },
    ],
    'boundary_title': 'We scope the job loop, not a feature catalogue',
    'boundary_body': (
        'A Companion / MVP App proves one critical path end to end. '
        'A Transactional App adds payments, admin, and live tracking. '
        'Full-Scale Platform covers multi-role realtime products with GPS, chat, or wallet logic. '
        'Store listing fees, push providers, and care plans stay separate so the build fee stays clear.'
    ),
    'policy_title': 'Standard terms & ownership',
    'policy_body': (
        'Payment: 50% deposit, 30% on staging approval, 20% before launch. '
        'Source, API, and store accounts stay with you. '
        'Google Play ($25), Apple Developer ($99/yr), hosting, SMS, WhatsApp, and AI tokens stay on your accounts. '
        'Founding clients who share a testimonial, logo, and brief case study get 15% off the initial build.'
    ),
    'cta_title': 'Need an app your team will actually open?',
    'cta_text': 'Tell us who uses it on site and what must happen before they leave — we’ll map Companion / MVP, Transactional, or Full-Scale scope.',
    'cta_label': 'Start an app project',
    'addons': [
        {'name': 'Admin Dashboard', 'scope': 'Logs, usage, and error views for your team', 'price': 'KSh 30,000'},
        {'name': 'WhatsApp AI Assistant', 'scope': 'Conversational AI via Meta Cloud API / BSP for customer support / alerts', 'price': 'KSh 20,000'},
        {'name': 'Additional Automation Flow', 'scope': 'One end-to-end workflow with conditions', 'price': 'KSh 15,000'},
        {'name': 'AI Document Processing', 'scope': 'Parse uploaded IDs, PDFs, or receipts into structured records', 'price': 'KSh 30,000'},
    ],
}

AI_AUTOMATION_SERVICE = {
    'headline': 'AI automation that handles the busywork for you.',
    'subheadline': (
        'Workflows, assistants, and document pipelines for teams that want repetitive work '
        'handled without adding headcount — with WhatsApp, M-Pesa, and CRM hooks included where they fit.'
    ),
    'offerings': [
        {
            'title': 'Single workflow sprints',
            'text': 'One complete automated workflow with handover docs — lead capture, follow-up, or receipts.',
        },
        {
            'title': 'AI support & lead agents',
            'text': 'Website or WhatsApp assistants trained on your FAQs / catalog in English and Swahili.',
        },
        {
            'title': 'Operations AI suites',
            'text': 'Multi-step pipelines connecting WhatsApp, M-Pesa verification, CRM updates, and weekly summaries.',
        },
        {
            'title': 'Document and knowledge tools',
            'text': 'Parse PDFs / receipts into records, or give your team semantic search over uploads.',
        },
    ],
    'packages_heading': 'From one workflow to assistants that run daily.',
    'packages': [
        {
            'name': 'Single Workflow Sprint',
            'price': 'From KSh 25,000',
            'target': 'One clear automation with handover',
            'features': [
                '1 complete automated workflow (e.g. lead capture → instant WhatsApp follow-up + CRM / Sheets sync, or automated receipt generation)',
                'Handover docs',
            ],
        },
        {
            'name': 'AI Support & Lead Agent',
            'price': 'From KSh 65,000',
            'target': 'Custom AI on website or WhatsApp',
            'features': [
                'Trained on your business FAQs / catalog (English & Swahili)',
                'Lead qualification',
                'Booking',
                'Human handoff',
            ],
            'featured': True,
        },
        {
            'name': 'Operations AI Suite',
            'price': 'From KSh 140,000+',
            'target': 'Multi-step pipelines across your stack',
            'features': [
                'Multi-step automation pipelines',
                'WhatsApp + M-Pesa verification hooks',
                'Database / CRM updates',
                'Automated weekly management summaries',
            ],
        },
    ],
    'boundary_title': 'Automation is scoped, not open-ended',
    'boundary_body': (
        'A Single Workflow Sprint covers one end-to-end flow with clear triggers. '
        'AI Support & Lead Agent covers a trained assistant with qualification and handoff. '
        'Operations AI Suite connects WhatsApp, M-Pesa, CRM, and reporting into managed pipelines. '
        'We write what is in and out before build starts so automation stays measurable, not open-ended.'
    ),
    'policy_title': 'Standard terms & pass-through costs',
    'policy_body': (
        'Payment: 50% deposit, 30% on staging approval, 20% before launch. '
        'Build fees cover design, integration, testing, and go-live. '
        'AI tokens, WhatsApp conversation fees, and SMS credits stay on your provider accounts. '
        'Founding clients who share a testimonial, logo, and brief case study get 15% off the initial build.'
    ),
    'cta_title': 'Ready to cut the manual follow\u2011ups?',
    'cta_text': 'Share the repetitive work you want handled — we’ll map a Single Workflow Sprint, AI Support & Lead Agent, or Operations AI Suite.',
    'cta_label': 'Start an automation project',
    'addons': [
        {'name': 'Additional Automation Flow', 'scope': 'One end-to-end workflow with conditions', 'price': 'KSh 15,000'},
        {'name': 'WhatsApp AI Assistant', 'scope': 'Conversational AI via Meta Cloud API / BSP', 'price': 'KSh 20,000'},
        {'name': 'Web AI Chatbot', 'scope': 'Site widget trained on your business knowledge', 'price': 'KSh 25,000'},
        {'name': 'AI Document Processing', 'scope': 'Parse PDFs / receipts into structured records', 'price': 'KSh 30,000'},
        {'name': 'Knowledge Search Engine', 'scope': 'Document upload and semantic search for your team', 'price': 'KSh 40,000'},
        {'name': 'Admin Dashboard', 'scope': 'Logs, usage, and error views for your team', 'price': 'KSh 30,000'},
    ],
}

VENTURE = {
    'headline': 'Expertise for equity with selected founders.',
    'subheadline': (
        'We partner with entrepreneurs who have a real problem to solve but need a technical partner. '
        'We contribute product and engineering capacity; you lead the business. '
        'Equity is negotiated. We are not a cash fund.'
    ),
    'reply_sla': '5–7 business days',
    'process': [
        {
            'title': 'Apply',
            'body': 'Submit your idea, market context, and what you need built.',
        },
        {
            'title': 'Assess',
            'body': (
                'We review the problem, market, founder commitment, and technical fit. '
                'Submitting does not guarantee acceptance.'
            ),
        },
        {
            'title': 'Discuss',
            'body': 'If there is a fit, we talk scope, roles, timeline, and a proposed equity arrangement.',
        },
        {
            'title': 'Agree',
            'body': 'Written partnership terms before any build starts — scope, equity, IP, and responsibilities.',
        },
        {
            'title': 'Build',
            'body': 'Milestone-based MVP design and development with clear deliverables and acceptance.',
        },
        {
            'title': 'Launch & stay',
            'body': (
                'Agreed initial support after launch. Longer-term technical work can continue '
                'under separate terms as the business grows.'
            ),
        },
    ],
    'what_we_bring': [
        'Expertise for equity — lower upfront cash than a full paid build',
        'A technical partner with ownership interest after launch',
        'You lead the business; we focus on product and engineering',
        'A defined MVP path with milestones — not an open-ended build',
        'Written partnership terms before any development starts',
    ],
    'what_we_look_for': [
        'A real problem with credible customer understanding',
        'Founder commitment to operations and go-to-market',
        'Willingness to share ownership',
        'A technical product at the core of the business — not a brochure site',
        'Serious thinking even at idea stage; research strengthens the case',
    ],
    'what_we_expect': [
        'You lead the business vision, market, and customer relationships',
        'You can commit meaningful time to building the company',
        'You take responsibility for operations and growth',
        'You collaborate openly on product decisions',
        'You are ready for a written agreement before development begins',
    ],
    'contribution': [
        'Idea assessment, feasibility, and architecture',
        'Product planning and requirements',
        'UI/UX and product design where the build needs it',
        'MVP development — web, mobile, backend, APIs, and AI as scoped',
        'Deployment, launch support, and agreed initial maintenance',
    ],
    'legal_note': (
        'Submitting an application does not create a partnership, shareholder relationship, '
        'or obligation to provide services. Terms are agreed only in a signed written agreement. '
        'We recommend you have your own legal adviser review any partnership documents before you sign.'
    ),
    'faqs': [
        {
            'question': 'Do you provide cash funding?',
            'answer': (
                'No. Our contribution is technical expertise, design, and build capacity. '
                'Cash is not the primary model.'
            ),
        },
        {
            'question': 'Do I need an existing company to apply?',
            'answer': (
                'Not always at the application stage. A company or legal entity is typically needed '
                'before equity is issued — that structure is defined with counsel before partnership begins.'
            ),
        },
        {
            'question': 'Can I apply with just an idea?',
            'answer': (
                'Yes, if the problem and market thinking are serious. '
                'Customer research, interviews, or early validation strengthens the case. '
                'A vague idea with no thinking behind it is unlikely to pass review.'
            ),
        },
        {
            'question': 'How does the equity arrangement work?',
            'answer': (
                'Equity is negotiated per deal after we understand scope, stage, and contribution. '
                'There is no fixed percentage published on this site.'
            ),
        },
        {
            'question': 'How much equity do you take?',
            'answer': (
                'It depends on the build scope, startup stage, and what each side contributes. '
                'Both sides need to feel the exchange is fair before anything is signed.'
            ),
        },
        {
            'question': 'Who owns the software developed?',
            'answer': (
                'Ownership is set in the signed agreement. Typically the company owns the product IP '
                'and we hold the agreed equity stake. The website is not a substitute for that agreement.'
            ),
        },
        {
            'question': 'What happens if the startup does not succeed?',
            'answer': (
                'Equity may be worthless — that risk is real on both sides. '
                'Exit terms for closure, acquisition, or departure live in the partnership agreement.'
            ),
        },
        {
            'question': 'Do you provide ongoing maintenance?',
            'answer': (
                'Initial support is as agreed in the partnership. '
                'Long-term maintenance, new features, and infrastructure costs are often covered '
                'under separate arrangements.'
            ),
        },
        {
            'question': 'How long does MVP development take?',
            'answer': (
                'It depends on scope. Timeline is agreed as milestones with clear deliverables — '
                'we do not publish a blanket delivery promise for every product.'
            ),
        },
        {
            'question': 'Can I work with another technical team later?',
            'answer': (
                'Possibly, depending on the signed agreement. '
                'Discuss this openly before partnership terms are finalised.'
            ),
        },
        {
            'question': 'Do you accept every startup application?',
            'answer': (
                'No. Partnerships are selective because each one is a real investment of our time and capacity.'
            ),
        },
        {
            'question': 'What if either party wants to leave the partnership?',
            'answer': (
                'Exit, vesting, and related terms are covered in the written partnership agreement. '
                'This page is not legal advice.'
            ),
        },
    ],
}

ABOUT = {
    'headline': 'Work that earns its place.',
    'hero_lede': (
        'A Nairobi studio for websites, business software, and AI automation — '
        'built for teams that need systems they can actually run.'
    ),
    'story_title': 'Who we are',
    'positioning': (
        'We build websites, business software, and AI automation your team can keep using — '
        'clear scopes, no lock-in, and access that stays in your hands.'
    ),
    'base': (
        'Based in Nairobi. We work with operators and founders across Kenya and the region — '
        'teams that need presence, operations, or automation to keep up with the day.'
    ),
    'build_intro': (
        'Three focused lines of work. Pick the one that matches the problem, '
        'or tell us if you need more than one.'
    ),
    'principles': [
        {
            'title': 'Useful over flashy',
            'body': 'No oversized builds where a focused site, system, or workflow will do.',
        },
        {
            'title': 'Nothing hidden',
            'body': 'You own the files, accounts, and credentials. No lock-in games.',
        },
        {
            'title': 'Built to last',
            'body': 'Solid web stacks, practical software, and AI workflows your team can keep using.',
        },
    ],
    'founder': {
        'name': 'James Mule',
        'role': 'Founder',
        'photo': 'img/jamesmatata.webp',
        'focus': (
            'Builds websites, business software, and AI automation for Kenyan and regional '
            'businesses — work that keeps up with the day, not another unused dashboard.'
        ),
        'detail': (
            'You work directly with the person scoping and shipping the project. '
            'No account layers, no surprise handoffs mid-build — one clear owner from brief to launch.'
        ),
    },
    'team_intro': (
        'Direct access to the people scoping and shipping — '
        'no account layers, no surprise handoffs mid-build.'
    ),
    'team': [
        {
            'name': 'James Mule',
            'role': 'Founder',
            'photo': 'img/jamesmatata.webp',
            'focus': (
                'Builds websites, business software, and AI automation for Kenyan and regional '
                'businesses — work that keeps up with the day, not another unused dashboard.'
            ),
            'detail': (
                'You work directly with the person scoping and shipping the project. '
                'No account layers, no surprise handoffs mid-build — one clear owner from brief to launch.'
            ),
            'socials': [],
        },
    ],
}

RETAINERS = {
    'headline': 'Hosting and care, billed separately so nothing is bundled.',
    'subheadline': (
        'Hosting keeps platforms online. Care keeps software and automation healthy. '
        'You always see which is which.'
    ),
    'hosting': [
        {
            'name': 'Basic Web Hosting',
            'price': 'KSh 1,500–3,000 / mo',
            'scope': 'Managed hosting, SSL renewal, weekly backups, uptime checks',
        },
        {
            'name': 'Business Web Hosting',
            'price': 'KSh 4,000–8,000 / mo',
            'scope': 'Faster hosting, daily backups, database snapshots, speed tuning',
        },
        {
            'name': 'Managed Cloud Infrastructure',
            'price': 'KSh 10,000 / mo',
            'scope': 'Dedicated VPS / cloud, database care, security patches, containers',
        },
    ],
    'maintenance': [
        {
            'name': 'Basic Web Maintenance',
            'price': 'KSh 5,000 / mo',
            'scope': 'Framework updates, security patches, weekly backup checks, minor bug fixes',
        },
        {
            'name': 'Business Web Maintenance',
            'price': 'KSh 10,000–20,000 / mo',
            'scope': 'Everything in Basic, plus developer hours for small layout updates and faster turnaround',
        },
        {
            'name': 'Software Care',
            'price': 'KSh 10,000 / mo',
            'scope': 'Server monitoring, database health checks, patches, error log reviews',
        },
        {
            'name': 'Business Care',
            'price': 'KSh 20,000 / mo',
            'scope': 'Everything in Software Care, plus hours for small improvements and priority response',
        },
        {
            'name': 'Automation Pipeline Care',
            'price': 'KSh 10,000 / mo',
            'scope': 'Watch for failed runs, check webhooks, keep APIs current, uptime checks',
        },
        {
            'name': 'AI Knowledge Management',
            'price': 'KSh 20,000 / mo',
            'scope': 'Everything in Automation Care, plus prompt checks and knowledge base refreshes',
        },
    ],
}

JOURNAL_FILTERS = [
    {'id': 'all', 'label': 'All'},
    {'id': 'websites', 'label': 'Websites'},
    {'id': 'business', 'label': 'Business software'},
    {'id': 'automation', 'label': 'Automation'},
    {'id': 'process', 'label': 'Process'},
    {'id': 'culture', 'label': 'Culture'},
    {'id': 'news', 'label': 'News'},
]

JOURNAL_CATEGORY_LABELS = {
    item['id']: item['label']
    for item in JOURNAL_FILTERS
    if item['id'] != 'all'
}

# Author posts here. categories = filter ids only.
# body = Markdown (headings, lists, bold, links).
# image = path under static/; if the file is missing, the UI shows a black block.
_JOURNAL_POSTS = [
    {
        'slug': 'when-a-spreadsheet-stops-being-enough',
        'title': 'When a spreadsheet stops being enough',
        'date': '2026-03-12',
        'image': 'img/journal/when-a-spreadsheet-stops-being-enough.jpg',
        'categories': ['business', 'process'],
        'excerpt': (
            'Excel can carry a business a long way — until two people edit the same sheet, '
            'stock numbers drift, and nobody trusts the totals. Here is how we decide when a '
            'focused system is worth building.'
        ),
        'body': """
Most operators we meet are not anti-software. They are anti-waste. A spreadsheet that worked for one person becomes fragile the moment the team grows — and the pain usually shows up in the same places.

We still recommend spreadsheets for early work. They are fast, cheap, and familiar. The question is not “Excel versus software.” It is “when does the cost of keeping the sheet exceed the cost of replacing it?”

## What the sheet was good at

For a sole trader or a tiny team, a well-kept workbook can handle stock, sales, and simple payroll notes. You see every cell. You can change a formula in five minutes. Nobody waits on a developer.

That phase is real. Pushing a custom system too early creates another problem: software nobody opens, licences nobody renews, and a process that still lives in WhatsApp.

## Signs it is time to move on

Watch for these patterns. One of them alone may be noise. Two or three together usually means the sheet is now a liability.

- **Two people editing the same file.** Version conflicts, overwritten rows, or “I thought you saved it.”
- **Stock counts that never match.** Physical stock and the sheet disagree every week, so people stop trusting either number.
- **Sales recorded twice — or not at all.** Someone writes in the book, someone else updates the sheet, and month-end becomes archaeology.
- **Friday-night reporting.** A manager rebuilds the same pivot every week because nobody trusts the dashboard that “almost” works.
- **Access lives on one laptop.** If that person is away, operations stall.

## What “enough system” actually means

We do not replace Excel with a giant platform. We replace the *painful* parts with small modules that match how the team already works.

Typical first modules:

1. **Stock movements** — in, out, adjustments, with a clear owner for each change
2. **Sales / invoices** — one place for what was sold, to whom, and whether it was paid
3. **Simple roles** — who can edit prices, who can only view reports

Everything else can wait. If the sheet still works for supplier notes or one-off calculations, leave it alone.

## How we decide with a client

We walk the real week with them — not a wishlist. We ask where time is lost, where money is lost, and where arguments start. Then we write a short boundary: what the first release will do, and what it will *not* do.

That boundary matters. Without it, “just a small system” becomes a year-long rebuild of every spreadsheet habit the business ever had.

## The outcome we aim for

A focused system earns its place when the team trusts the numbers again, handovers stop depending on one person’s file, and Friday night is free for something other than rebuilding a report.

If your sheet still carries the work cleanly, keep it. When it starts costing trust, that is when a focused build is worth the conversation.
""",
    },
    {
        'slug': 'whatsapp-is-not-your-crm',
        'title': 'WhatsApp is not your CRM',
        'date': '2026-02-18',
        'image': 'img/journal/whatsapp-is-not-your-crm.jpg',
        'categories': ['automation', 'business'],
        'excerpt': (
            'Leads arrive in chats, get answered late, and disappear into personal phones. '
            'Automation can catch that without replacing how your team already talks to customers.'
        ),
        'body': """
WhatsApp is where customers actually write. In Kenya and across the region, that is not a trend — it is the default. The problem is not the channel. The problem is that follow-ups, quotes, and “I’ll get back to you” live inside one person’s handset.

When that person is busy, on leave, or simply overwhelmed, leads go quiet. Nobody can see the backlog. Nobody can measure response time. The business feels the loss weeks later as “slow months,” without a clear trail of what slipped.

## Why a full CRM often fails here

Many teams have tried “proper” CRM tools. The login sits unused after two weeks because:

- Staff already live in WhatsApp and do not want a second inbox
- Capturing every field feels heavier than just replying to the customer
- The CRM was sold as a complete sales machine when the real need was simpler: **do not lose the enquiry**

Forcing a heavy CRM on top of WhatsApp usually creates ghost data — or no data at all.

## What works instead

Treat WhatsApp as the conversation layer. Put a thin system underneath it for memory and routing.

### A practical first flow

1. **Capture** — when a new enquiry arrives (form, ad, or shared business number), log name, contact, and what they asked for
2. **Acknowledge** — send a clear first reply so the customer knows someone is on it
3. **Route** — assign the chat or ticket to the right person (sales, bookings, support)
4. **Follow up** — remind the owner if there is no reply within an agreed window
5. **Close the loop** — mark won, lost, or needs a call — with a short reason

Staff still talk on WhatsApp. The system remembers what the phone forgets.

## Rules that keep automation useful

- **One flow first.** Pick the enquiry type that loses the most money or time. Automate that path only.
- **Humans stay in control.** Automation drafts or routes; people handle judgment calls and pricing.
- **Usage costs stay visible.** WhatsApp Business API conversation fees and any AI usage should sit on the client’s accounts — no surprise middleman bills.
- **Expand only after trust.** If the first flow saves hours a week and the team leans on it, then add the next step.

## What this is not

This is not “replace your salespeople with bots.” Customers can smell a dead-end chatbot. The goal is fewer dropped threads, clearer ownership, and a record you can review when something goes wrong.

## When to start the conversation with us

If leads regularly die in personal chats, if only one person knows who asked for what, or if you are paying for ads but cannot say what happened after the first message — that is enough signal.

We scope a single workflow, wire it to how you already talk to customers, and leave you with accounts and credentials you own. Start small. Measure reply time and closed loops. Grow from there.
""",
    },
    {
        'slug': 'websites-that-bring-work-not-just-looks',
        'title': 'Websites that bring work, not just looks',
        'date': '2026-01-28',
        'image': 'img/journal/websites-that-bring-work-not-just-looks.jpg',
        'categories': ['websites'],
        'excerpt': (
            'A polished site that hides contact paths loses enquiries. Clear pages, WhatsApp reach, '
            'and a form that asks the right questions beat decoration every time.'
        ),
        'body': """
We measure a website by whether it brings useful conversations — calls, WhatsApp messages, or briefs complete enough to quote. Pretty alone is not a result. A site that looks expensive but buries the phone number is expensive in the wrong way.

Operators do not need twelve pages of vague mission language. They need visitors to understand what is offered, who it is for, and how to start a conversation without hunting.

## What “bringing work” looks like

Useful enquiries share a few traits:

- The visitor already knows the service category (website, software, automation — or your own offer)
- They can reach you in one or two taps from any page
- The form or WhatsApp prompt asks enough to reply intelligently — not twenty empty fields

If your inbox fills with “I saw your site, how much?” and nothing else, the site is attracting attention but not preparing the conversation.

## Pages that usually earn their keep

We prefer fewer, stronger pages over a bloated sitemap.

1. **Home** — who you help, what you do, and a clear next step
2. **Services / offers** — concrete outcomes and starting points, not jargon
3. **Work / proof** — real projects or before/after outcomes where you have them
4. **About** — enough trust to feel human, not a novel
5. **Contact** — phone, WhatsApp, email, and a form that respects the visitor’s time

Blog or journal content helps when it answers real objections. It should not delay shipping a site that can already take enquiries.

## Contact paths that should never be optional

On every major screen, someone should be able to:

- Message on WhatsApp
- Call
- Submit a short form

Hide those and you train people to bounce. Especially on mobile, a floating or persistent WhatsApp path often outperforms a buried footer link.

## Forms that help you quote

A good form is short and pointed. Ask for:

- Who they are and how to reach them
- What they need in one sentence
- Rough timing or urgency
- Anything that changes scope (locations, integrations, number of users)

Skip fields you will never use. Every extra question is a reason to abandon the page.

## Design still matters — in service of the enquiry

Typography, spacing, and photography build trust. Slow animation, unclear hierarchy, and decorative clutter compete with the next step.

**Design still matters.** It just has to serve the enquiry, not compete with it.

## How we usually approach a build

We start from the enquiry goal, write the structure and copy around that goal, then design and build. Hosting and domains sit under your accounts. You should be able to change a phone number or swap a photo without waiting on a mystery vendor.

If your current site looks fine but the phone stays quiet, the fix is rarely “more colour.” It is clearer offers, stronger proof, and contact paths people cannot miss.
""",
    },
    {
        'slug': 'own-your-accounts-own-your-system',
        'title': 'Own your accounts, own your system',
        'date': '2025-12-09',
        'image': 'img/journal/own-your-accounts-own-your-system.jpg',
        'categories': ['process', 'websites', 'business', 'culture'],
        'excerpt': (
            'Hosting, domains, and source code should sit under your name. '
            'If a vendor can lock you out, the relationship already costs too much — '
            'even before the invoice arrives.'
        ),
        'body': """
We hand over repositories, cloud logins, and production credentials. You should be able to move, hire elsewhere, or pause without asking permission. That is not a slogan at the end of a contract — it is how the project is set up from day one.

Too many businesses discover ownership only when something breaks: the developer stops answering, the agency raises prices, or a domain renewal fails because it sat on someone else’s card.

## What “owning it” means in practice

Ownership is a checklist, not a feeling.

- **Domain** — registered in your name (or your company’s), with renewal alerts you receive
- **Hosting / cloud** — project lives in *your* AWS, Railway, Vercel, DigitalOcean, or similar account
- **Source code** — in a repository you control (GitHub, GitLab, etc.), with access you can revoke
- **Email / DNS** — records you can edit without waiting on a middleman
- **Third-party tools** — WhatsApp Business, payment providers, analytics: billed to you, documented for you

If any of those sit only under a vendor’s personal account, you are renting your own operations.

## Why vendors resist this

Some prefer lock-in because it guarantees renewals. Others simply never thought about handover. Either way, the cost lands on you when you need a change and nobody has the password.

We work the other way: your accounts, our build, clear documentation. If you keep us on a retainer, it is because the work is useful — not because you are trapped.

## What we deliver at handover

A typical handover pack includes:

1. Where the code lives and how to clone it
2. Where production runs and how to deploy
3. Environment variables and secrets (shared securely, then rotated if needed)
4. Domain and DNS notes
5. Who to contact for which provider (hosting, WhatsApp, payments)

You should not need us online to renew a domain or reset a staff password.

## How this speeds delivery

Paradoxically, clear ownership makes projects *faster*. Nobody waits mid-sprint for “can you share the hosting login?” Access is decided up front. Decisions stay with the people who will live with the system.

## Red flags to watch for

- “We host everything for you” with no export path
- Source code “included” but never delivered
- Domains bought on a freelancer’s account “for convenience”
- Invoices for tools you cannot see in your own billing dashboard

Any one of these is worth fixing before the relationship gets expensive.

## The standard we hold ourselves to

Useful over flashy. Nothing hidden. Proven tools. That includes the unglamorous part: paperwork, logins, and the right to leave.

If you are unsure who owns your current site or system, start there. List domains, hosts, and repos. Put gaps on paper. Then decide whether to fix ownership with your current partner — or bring the next build into accounts that are already yours.
""",
    },
    {
        'slug': 'scope-before-screens',
        'title': 'Scope before screens',
        'date': '2025-11-18',
        'image': 'img/journal/scope-before-screens.jpg',
        'categories': ['process', 'business'],
        'excerpt': (
            'Pretty mockups feel like progress. A written boundary — what ships, what waits — '
            'is what keeps a build from sprawling.'
        ),
        'body': """
Teams often ask for screens first. Mood boards, wireframes, a homepage hero. That work has value — later. Before pixels, you need a boundary: who this is for, what problem it solves this month, and what it will not try to solve.

Without that boundary, every stakeholder adds a “small” feature. The small features stack. Launch dates slip. The team ships something nobody fully owns.

## What a useful scope looks like

A short document beats a long deck. We aim for something a founder can read in ten minutes:

1. **Outcome** — the change you will feel in operations or revenue
2. **Users** — who touches the system weekly
3. **Must-haves** — the path that earns the build
4. **Out of scope** — named clearly so it does not sneak back in
5. **Success check** — how you will know week one that it worked

If you cannot write those five points, you are not ready to design screens.

## Why screens early create false confidence

A polished Figma file looks finished. Stakeholders approve colours while the real risk — integrations, data ownership, who updates stock — stays fuzzy. Then build starts and the fuzzy parts become change requests.

We reverse the order: agree the path, then design the screens that serve it.

## How we run the first conversations

We ask what a normal week looks like. Where time is lost. Where money leaks. Where arguments start. We listen for workarounds — WhatsApp groups, side spreadsheets, “ask James.” Those workarounds are the product brief in disguise.

Then we write the boundary back to you in plain language. You edit it. Only after that do we move into UI.

## Protecting the build once it starts

Scope is not a cage; it is a traffic light. New ideas go into a later list unless they block the first release. That habit keeps trust high: you see progress on what you agreed, not a moving target.

## When to push back on us

If we jump to layouts before you have a written outcome, stop us. The same rule applies to any partner. Screens are the reward for clarity — not a substitute for it.
""",
    },
    {
        'slug': 'mpesa-in-the-flow-not-bolted-on',
        'title': 'M-Pesa in the flow, not bolted on',
        'date': '2025-10-30',
        'image': 'img/journal/mpesa-in-the-flow-not-bolted-on.jpg',
        'categories': ['websites', 'business'],
        'excerpt': (
            'Payment should sit inside the same path as the order or booking — '
            'not a screenshot ritual after the fact.'
        ),
        'body': """
In Kenya, M-Pesa is not an optional add-on. It is how money moves. The mistake is treating it as a button stuck on the end of a half-finished process: customer pays, sends a screenshot, someone checks a phone, someone else updates a sheet.

That ritual fails at peak volume. Tickets get marked paid when they were not. Or paid orders sit waiting because nobody saw the message.

## Put confirmation in the system of record

A useful flow looks like this:

1. Customer commits to an order, booking, or invoice
2. STK Push or paybill collection starts from *your* shortcode or till — under accounts you own
3. The provider confirms payment to your backend
4. Only then does the kitchen, desk, or fulfilment queue see the work

Humans still handle exceptions. The default path does not depend on a screenshot.

## What breaks when payment is informal

- Disputes with no trail (“I paid”)
- Double fulfilment or missed fulfilment
- Staff arguing over who confirmed what
- Month-end reconciliation that eats a weekend

If your busiest hours rely on personal phones for proof of payment, you already feel these costs.

## Design choices that matter

- **Waive path** — managers need a controlled way to mark complementary or cash exceptions without opening every order to edit
- **Failed STK** — clear retry, not a dead end
- **Roles** — not everyone should reverse a payment flag
- **Customer copy** — receipts and status language that match how you talk in the shop

## Ownership again

Daraja apps, till numbers, and callbacks should live under the business. We wire the flow; you keep the credentials. When something fails at 9pm on a Friday, you should not need a freelancer’s personal developer portal.

## Start with one journey

Do not “add M-Pesa everywhere.” Pick the journey that loses the most money when payment is fuzzy — dinner orders, clinic deposits, wholesale invoices — and make that path solid. Expand after the team trusts it.
""",
    },
    {
        'slug': 'one-workflow-beats-a-platform',
        'title': 'One workflow beats a platform',
        'date': '2025-10-07',
        'image': 'img/journal/one-workflow-beats-a-platform.jpg',
        'categories': ['automation', 'process', 'news'],
        'excerpt': (
            'Buy less software. Automate the one path that burns hours every week — '
            'then decide if you need anything else.'
        ),
        'body': """
Platform pitches promise everything: CRM, HR, inventory, marketing, AI assistants. Operators buy the suite, turn on five modules, and still run the real work in WhatsApp. Licence fees continue. Trust does not.

We take the opposite bet. Find the workflow that hurts most. Automate that path. Measure the hours returned. Only then open the next conversation.

## How to pick the first workflow

Ask three questions:

1. Where does the team lose a half-day every week?
2. Where does money leak because something was late or forgotten?
3. Where does only one person know the truth?

The intersection of those answers is your first build.

## Examples that earn their place

- Routing new academy leads so nobody sits unanswered overnight
- Pushing paid guest requests into a hotel desk queue
- Triaging support tickets so urgent issues surface first
- Logging farm-coop payments so the treasurer is not the bottleneck

None of these need an enterprise suite. They need a clear trigger, a clear owner, and a record.

## What we refuse to do on day one

- Replace every tool the team already trusts
- Add AI where a rule and a reminder would do
- Bundle hosting, care, and mystery markups into one opaque fee

Clarity beats theatre.

## Expanding without sprawl

After the first workflow sticks, the next one should reuse the same principles: your accounts, written scope, handover you can survive without us. A second workflow is a choice — not an upsell trap baked into month one.

## A simple success test

Two weeks after launch, ask the person who used to do the painful work: “Would you go back?” If the answer is no, you bought the right size of software. If they shrug, shrink the scope and try again — do not buy a bigger platform to hide the miss.
""",
    },
    {
        'slug': 'handover-is-part-of-the-build',
        'title': 'Handover is part of the build',
        'date': '2025-09-16',
        'image': 'img/journal/handover-is-part-of-the-build.jpg',
        'categories': ['process', 'culture'],
        'excerpt': (
            'Launch without docs and access is not launch. '
            'Handover belongs on the same timeline as the last feature.'
        ),
        'body': """
Projects die quietly after “go live.” The site works. The system takes orders. Then a password expires, a staff member leaves, or a domain renews on a card nobody recognises. Panic follows — not because the code failed, but because handover never happened.

We treat handover as a milestone with the same weight as the first deploy.

## What belongs in the handover

- Where code lives and who has admin
- Where production runs and how to ship a change
- Environment secrets (shared securely, then your team owns rotation)
- Domains, DNS, and email notes
- Third-party consoles: payments, WhatsApp, analytics
- A one-page “if X breaks, check Y” list for the first month

If that pack is missing, the project is incomplete — even if users are clicking around happily.

## Schedule it early

Do not leave docs for “when we have time.” Time after launch belongs to operations, not archaeology. We block handover tasks in the same plan as features: accounts created up front, access reviewed mid-build, walkthrough before final invoice.

## Train the people who will live with it

A thirty-minute call with the person who updates prices or assigns tickets beats a PDF nobody opens. Show the real screens. Let them click. Record the session if they want it.

## Retainer is optional; ownership is not

Some clients keep us on care plans for monitoring and small changes. That is fine. It should be a choice. You must be able to renew hosting, reset a user, and export data without us online.

## Red flag language

Watch for “we’ll send everything later,” “the hosting is under our agency account for now,” or “the repo is private on my GitHub.” Later rarely comes. Now is cheaper.

## The standard

Useful over flashy. Nothing hidden. Handover is how those lines become real for the people who run the business after we leave the chat.
""",
    },
    {
        'slug': 'stop-rebuilding-the-same-report',
        'title': 'Stop rebuilding the same report',
        'date': '2025-08-22',
        'image': 'img/journal/stop-rebuilding-the-same-report.jpg',
        'categories': ['business', 'automation', 'news'],
        'excerpt': (
            'If Friday night means exporting three sheets and rebuilding a pivot, '
            'you do not need more discipline — you need a trusted source of truth.'
        ),
        'body': """
Every growing team has a ritual: someone exports sales, cleans stock, pastes into a “master” workbook, and builds the same chart the board saw last month. It feels responsible. It is also a tax on the people who should be deciding, not formatting.

When the ritual fails — wrong week, wrong filter, two versions of truth — trust collapses. Meetings argue about numbers instead of next actions.

## Why the ritual persists

- The live system is incomplete or hard to trust
- Reports were never designed; they grew from someone’s personal spreadsheet
- Only one person knows the formulas, so nobody dares automate

Fear of a wrong dashboard keeps the manual rebuild alive.

## A better first step than “BI platform”

Start with one weekly question the business already asks out loud. Examples:

- What did we sell, and what is still unpaid?
- What left stock, and what should we reorder?
- Which leads sat more than a day without a reply?

Build a single view that answers that question from the system of record. Make it boring and correct. Then stop exporting for that question.

## Rules for reports people will use

- **One owner** for definitions (what counts as a sale, what counts as paid)
- **No silent filters** — if the view excludes voids or complimentary, say so on the screen
- **Mobile-readable** for managers who check between meetings
- **Export optional** — available, not required for the weekly rhythm

## Automation belongs after trust

Do not auto-email a PDF to twenty people until the number on screen matches what ops already believes. Automating a wrong report just spreads the wrong report faster.

## How we approach it

We map the Friday ritual, name the painful question, and wire a first dashboard or digest from data you already capture — or we fix capture first if the data is garbage. Hosting and access stay under your accounts.

If your best people spend their best hours rebuilding the same pivot, that is not hustle. That is a missing product. Fix the source of truth, then give Friday night back.
""",
    },
]


def _resolve_journal_image(image_path):
    """Return image path only when the file exists under static/; else None (black UI)."""
    return _static_media(image_path)


def _render_journal_body(body):
    """Render Markdown body to HTML for the detail page."""
    text = body if isinstance(body, str) else '\n\n'.join(body)
    return markdown.markdown(
        text.strip(),
        extensions=['sane_lists', 'smarty', 'nl2br'],
        output_format='html5',
    )


_JOURNAL_CARD_COLORS = (
    '#1e3a8a',
    '#1e40af',
    '#2563eb',
    '#3b82f6',
    '#1d4ed8',
    '#172554',
)


def _normalize_journal_post(post):
    """Resolve category ids to labels; render Markdown; drop missing images."""
    categories = []
    for cat_id in post['categories']:
        label = JOURNAL_CATEGORY_LABELS.get(cat_id)
        if not label:
            raise ValueError(f"Unknown journal category id: {cat_id!r} (post {post['slug']!r})")
        categories.append({'id': cat_id, 'label': label})

    slug = post.get('slug') or ''
    card_color = post.get('card_color') or _JOURNAL_CARD_COLORS[
        sum(ord(ch) for ch in slug) % len(_JOURNAL_CARD_COLORS)
    ]

    return {
        **post,
        'image': _resolve_journal_image(post.get('image')),
        'card_color': card_color,
        'categories': categories,
        'body_html': _render_journal_body(post['body']),
    }


JOURNAL_POSTS = [_normalize_journal_post(post) for post in _JOURNAL_POSTS]


def get_journal_post(slug):
    for post in JOURNAL_POSTS:
        if post['slug'] == slug:
            return post
    return None


def get_related_journal_posts(slug, limit=3):
    """Up to `limit` other posts, preferring shared categories."""
    current = get_journal_post(slug)
    if current is None:
        return []

    current_cats = {cat['id'] for cat in current.get('categories') or []}
    others = [post for post in JOURNAL_POSTS if post['slug'] != slug]

    def score(post):
        cats = {cat['id'] for cat in post.get('categories') or []}
        return (len(current_cats & cats), post.get('date') or '')

    others.sort(key=score, reverse=True)
    return others[:limit]
