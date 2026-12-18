# Parogedo content upload guide

Use this document when adding **Work** (projects / demos) and **Journal** posts in Django admin. Follow it so every piece matches site voice, length, and media style. Paste the **AI prompts** into any model when you need copy rewritten to standard.

---

## Global voice and style

### Voice

- Direct, practical, calm. Speak like a builder explaining real work.
- Prefer plain words over jargon. Explain outcomes, not buzzwords.
- First person plural for Parogedo (“we”). Third person for the client or product.
- Honest about demos: never invent a fake client story for demo products.
- Prefer present tense for product behaviour; past tense for what changed after launch.

### Style rules (required)

- **Avoid heavy hyphen use.** Prefer spaces or rephrasing. Keep brand forms only: `M-Pesa`, `Wi-Fi`.
- No em dashes (`—`). Use a period, comma, or colon instead.
- No keyword stuffing. No “best in Nairobi” style claims.
- Numbers: use digits (`6 weeks`, `3 roles`). Price ranges: `KSh 1,500 to 3,000`.
- Titles: short, concrete, Title Case or sentence case consistently within type (see below).
- No emoji in admin fields unless the live design already uses them (it does not).

### Brand colours (fallback cards)

When there is no image, set `card_color` to one of:

| Use | Hex |
| --- | --- |
| Primary dark (site canvas) | `#0f172a` |
| Accent navy | `#1e3a8a` |
| Elevated surface | `#1e293b` |
| Deeper ink | `#0b1220` |

Default for new projects if unsure: `#0f172a` or `#1e3a8a`.

---

## Work (projects and demos)

Admin: **Projects & demos**

### Types

| Kind | Use when | Do not |
| --- | --- | --- |
| **Client** | Commissioned work for a real partner | Invent results you cannot stand behind |
| **Demo** | Parogedo-built product sample | Add partnership name / fake client story |
| **Venture** | Equity partnership (tick `is_venture`) | Mix paid-client framing with equity framing |

### Media

#### Thumbnail / cover (`hero_image`)

Used on Work grid cards, homepage “Work we shipped”, and the project detail cover.

| Spec | Recommendation |
| --- | --- |
| Aspect ratio | **3:2** (cards crop to 3:2; detail also uses a wide cover) |
| Export size | **1800 × 1200** px (or larger at 3:2) |
| Format | WebP preferred, JPEG ok; under ~400 KB if possible |
| Framing | Product UI, real context, or a strong still. Not a busy collage. |
| Safe area | Keep important UI away from extreme edges; cards crop slightly |
| Fallback | If no image, set `card_color` |

Optional `hero_video`: short silent loop, same framing idea, mp4/webm, keep file small.

#### Gallery images (inline “Gallery images”)

| Spec | Recommendation |
| --- | --- |
| Aspect ratio | **4:3** or **16:9** (detail gallery is flexible; stay consistent per project) |
| Export size | **1600 × 1200** (4:3) or **1920 × 1080** (16:9) |
| Count | **3 to 6** frames for a solid case study |
| Caption | One short line: what the screen is, not marketing fluff |
| Order | Top of list = most important frame |

**Caption examples**

- Kitchen board. Paid orders with station notes.
- Guest checkout on mobile.
- Daily summary of orders and M-Pesa settles.

### Field by field (Work)

| Field | How it should look | Length guide |
| --- | --- | --- |
| **Title** | Concrete product or outcome name. No slogan. | 2 to 6 words |
| **Slug** | Auto from title; lowercase, hyphens only in the URL slug | — |
| **Kind** | Client / Demo | — |
| **Category** | One of: Websites, Apps, Software, Automation | — |
| **Problem** | The pain before the build. One or two sentences. | ~12 to 28 words |
| **Outcome** | Result / summary. Shown on cards and detail hero. One sentence preferred. | ~12 to 28 words |
| **card_color** | Hex fallback | see table above |
| **Demo URL / Live URL** | Demos → Demo URL. Clients → Live URL. Leave blank if not public. | — |
| **External label** | Optional button text. Else defaults to Explore demo / View live site. | 2 to 4 words |
| **Partnership** | Another company that worked with Parogedo on the project. Not the client, and not a venture. Name + optional URL. Leave blank if there was no partner company. | — |
| **is_venture / is_featured / published** | Tick only when true. Featured appears on home. | — |
| **Industry** | Plain sector label | e.g. Restaurants |
| **Location** | City or region if relevant; optional | e.g. Nairobi |
| **Timeline** (`delivery_sla`) | Human duration | e.g. 6 weeks |
| **Stack** | One tech per line | Django, React Native |
| **Services delivered** | One chip per line; match real offering names | e.g. Growth & CMS |
| **Challenge** | Short narrative paragraph of the situation | 40 to 90 words |
| **Challenge points** | One bullet per line | 3 to 5 lines |
| **Approach** (`architecture`) | What you built and how it fits together | 40 to 90 words |
| **Approach points** | One bullet per line | 3 to 5 lines |
| **Phases** | One per line: `Title \| Body` | 2 to 4 phases |
| **Deliverables** | One shipped item per line | 4 to 8 lines |
| **Impact** | One outcome bullet per line | 3 to 5 lines |
| **Showcase** | Optional UI highlights; follow admin format if used | sparingly |

### Work examples (good)

**Title:** Coastal Grill Ordering Hub  

**Problem:** Phone only orders and lost tickets during peak dinner service.  

**Outcome:** Guests order and pay from the table with kitchen boards and M-Pesa confirmation so peak nights stop losing tickets.  

**Impact lines:**

```text
Handwritten tickets dropped out of Friday to Saturday peak within two weekends of go live
Managers gained searchable order and payment history
Menu changes became a two minute admin task instead of a reprint
```

### Work AI prompts

Copy the block you need. Replace the bracketed parts. Ask the model to **return only the field value** unless you ask for a full pack.

#### Full project pack

```text
You are writing Parogedo website case study copy for Django admin.

Voice: direct, practical, calm. No hype. No em dashes. Avoid hyphens except M-Pesa and Wi-Fi. Prefer periods and commas. No fake clients for demos.

Project type: [Client | Demo | Venture]
Category: [Websites | Apps | Software | Automation]
Raw notes:
[paste notes]

Return these fields as a labelled list:
Title
Problem (one or two sentences)
Outcome (one sentence)
Industry
Location (optional)
Timeline
Stack (one per line)
Services delivered (one per line)
Challenge (one short paragraph)
Challenge points (3 to 5 lines)
Approach (one short paragraph)
Approach points (3 to 5 lines)
Phases (2 to 4 lines as Title | Body)
Deliverables (4 to 8 lines)
Impact (3 to 5 lines)
Gallery captions (3 to 6 short lines)
```

#### Thumbnail / cover brief (for an image model or designer)

```text
Create a product cover thumbnail for a Parogedo case study.

Aspect ratio: 3:2
Export: 1800x1200
Style: clean, modern, realistic product UI or workplace context. Dark navy / slate feel (#0f172a, #1e3a8a). No logos of other brands unless provided. No text heavy posters. No collage. Single clear subject. Leave a quiet margin at the edges for crop.

Project: [title]
What to show: [e.g. phone showing guest checkout, kitchen tablet with order board]
```

#### Gallery caption rewrite

```text
Rewrite these gallery captions for Parogedo. One short sentence each. No em dashes. No hyphens except M-Pesa. Describe what the screen or photo is.

[paste captions]
```

#### Outcome only

```text
Write one Outcome sentence for a Parogedo work card. Practical, specific, no hype, no em dashes, avoid hyphens except M-Pesa.

Problem: [problem]
What shipped: [notes]
```

---

## Journal

Admin: **Journal posts**

### Purpose

Practical writing from the work: operators, founders, and teams who need clearer systems. Not personal blogging. Not SEO keyword essays.

### Media

#### Cover (`image`)

Used on journal cards and article header.

| Spec | Recommendation |
| --- | --- |
| Aspect ratio | **16:9** for article header; cards may crop toward portrait on some layouts, so keep subject centred |
| Export size | **1920 × 1080** px |
| Format | WebP preferred; under ~350 KB if possible |
| Framing | One clear subject (desk, screen, workshop context). Avoid stock cliché handshakes. |
| Fallback | `card_color` if no image |

### Field by field (Journal)

| Field | How it should look | Length guide |
| --- | --- | --- |
| **Title** | Clear promise or tension. Sentence case preferred. | ~6 to 12 words |
| **Slug** | Auto from title | — |
| **Publish date** | Real publish date | — |
| **Excerpt** | Card + meta description. One or two sentences. | ~20 to 40 words |
| **Body** | Markdown. Short sections. H2 for main sections. Lists when useful. | 600 to 1,200 words typical |
| **Categories** | One or more journal filters that fit | — |
| **Featured / Published** | Featured sorts first; publish when ready | — |

### Body structure (recommended)

1. Opening: the real situation (2 to 4 short paragraphs)
2. What goes wrong (bullets or short section)
3. A practical frame or checklist (numbered or bullets)
4. How Parogedo approaches it (without hard sell)
5. Closing: what to do next week

### Journal examples (good)

**Title:** When a spreadsheet stops being enough  

**Excerpt:** Spreadsheets can carry a business a long way until two people edit the same sheet and trust collapses. Here is how to tell when you need a real system.  

### Journal AI prompts

#### Full article

```text
You are writing a Parogedo Journal article for the public website.

Voice: direct, practical, calm. Operator and founder audience. No hype. No em dashes. Avoid hyphens except M-Pesa and Wi-Fi. Prefer periods and commas. Soft mention of Parogedo only where natural. No hard CTA spam.

Topic: [topic]
Audience: [e.g. wholesale ops, clinic owners, founders]
Notes:
[paste notes]

Return:
Title
Excerpt (20 to 40 words)
Body in Markdown with H2 sections, about 700 to 1000 words
Suggested categories from: Websites, Apps, Software, Automation, Ventures, Studio (use only what fits)
```

#### Excerpt only

```text
Write a Parogedo journal excerpt (20 to 40 words). Clear, practical, no em dashes, avoid hyphens except M-Pesa.

Title: [title]
Article summary: [notes]
```

#### Cover image brief

```text
Create a journal cover image for Parogedo.

Aspect ratio: 16:9
Export: 1920x1080
Style: calm, modern, documentary. Dark navy / slate palette (#0f172a, #1e3a8a). Single subject. No big typography. No fake UI text unless provided. Quiet edges for crop.

Article title: [title]
Scene: [e.g. laptop with a simple ops dashboard in a small office]
```

#### Tone rewrite

```text
Rewrite the following journal draft into Parogedo voice.
Rules: no em dashes; avoid hyphens except M-Pesa and Wi-Fi; shorter paragraphs; keep meaning; Markdown headings allowed.

[paste draft]
```

---

## Upload checklist

### Before publishing Work

- [ ] Kind is correct (Client / Demo)
- [ ] Category filter matches the work
- [ ] Problem + Outcome read cleanly on a card
- [ ] Hero image is 3:2 (or solid `card_color`)
- [ ] Gallery 3+ images with short captions
- [ ] Demo vs Live URL set on the right field
- [ ] Partnership blank for demos
- [ ] Copy checked for em dashes and unnecessary hyphens
- [ ] Published only when ready; Featured only if it should appear on home

### Before publishing Journal

- [ ] Title is clear without clickbait
- [ ] Excerpt works as a meta description
- [ ] Body is Markdown with scannable H2s
- [ ] Cover is 16:9 (or `card_color`)
- [ ] Categories selected
- [ ] Voice matches this guide
- [ ] Published date set

---

## Quick reference: where things appear

| Content | Surfaces |
| --- | --- |
| Project Outcome | Work cards, detail hero, SEO description |
| Project Problem | Cards / supporting copy when used |
| Project hero image | Work grid, home studio cards, detail cover |
| Project gallery | Detail gallery |
| Journal excerpt | Journal cards, SEO description |
| Journal body | Article page (Markdown → HTML) |
| Journal image | Journal cards, article header |

---

## Consistency command (give this to AI for any future piece)

```text
Follow docs/CONTENT_UPLOAD_GUIDE.md for Parogedo.
Match voice and style exactly: practical, calm, no hype, no em dashes, avoid hyphens except M-Pesa and Wi-Fi.
For Work, fill admin fields as specified in that guide.
For Journal, return Title, Excerpt, Markdown body, and categories.
Return clean field values ready to paste into Django admin.
```
