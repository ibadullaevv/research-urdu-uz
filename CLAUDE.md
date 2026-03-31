# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Django 6.0.3 web application for a university research center (Ilmiy-innovatsion markaz). Multi-language (Uzbek/Russian/English) institutional site with research labs, projects, publications, partnerships, and news.

## Common Commands

```bash
python manage.py runserver          # Start dev server
python manage.py makemigrations     # Create migrations after model changes
python manage.py migrate            # Apply migrations
python manage.py createsuperuser    # Create admin user
python manage.py collectstatic      # Collect static files
python manage.py makemessages -l ru -l en  # Extract translation strings
python manage.py compilemessages    # Compile .po translation files
```

## Architecture

**Django project layout:** `config/` holds settings, urls, wsgi/asgi. All ten domain apps live under `apps/` package.

**Key dependencies:** Django 6.0.3, django-modeltranslation 0.20.2, Pillow 12.1.1, SQLite3.

### Apps and Their Roles

| App | Purpose | Key Models |
|-----|---------|------------|
| `apps.core` | Homepage, contact page, site-wide context | Banner, AboutCenter, ContactInfo, ContactMessage |
| `apps.centers` | Research center profiles | Center (mission, goals, charter PDF) |
| `apps.research` | Research direction taxonomy | ResearchDirection (M2M with Laboratory) |
| `apps.laboratories` | Labs with staff and equipment | Laboratory, Equipment, Staff |
| `apps.projects` | Grant/project tracking with filters | Project (type: state/international/internal) |
| `apps.results` | Publications and dissertations | Result (type: scopus/wos/patent/monograph/dissertation) |
| `apps.innovations` | Patents and prototypes | Innovation (type: patent/industry/commercial/prototype) |
| `apps.cooperation` | International partnerships | Partner, Memorandum |
| `apps.services` | Lab services offered | Service |
| `apps.news` | News with categories and view counter | News (category: seminar/conference/grant/defense/other) |

### Cross-App Relationships

- `Laboratory` → `Center` (FK), `ResearchDirection` (M2M)
- `Project`, `Result`, `Innovation`, `Service` → `Laboratory` (FK, optional)
- `Project` → `ResearchDirection` (FK, optional)
- `Equipment`, `Staff` → `Laboratory` (FK)
- `Memorandum` → `Partner` (FK)
- `core.views.home` imports from all apps to build the homepage

### Internationalization

- `django-modeltranslation` adds `_uz`, `_ru`, `_en` suffixed columns for translated fields
- `modeltranslation` MUST be listed before `django.contrib.admin` in INSTALLED_APPS
- Each app has `translation.py` registering translatable fields
- URLs use `i18n_patterns` — all routes are prefixed with language code (`/uz/`, `/ru/`, `/en/`)
- `core.context_processors.global_context` provides `LANGUAGES` and `current_language` to all templates
- Default language: Uzbek (`uz`)

### Template Convention

- Templates live in `templates/<app_name>/` with names `list.html` and `detail.html`
- Exception: `core/home.html` and `core/contact.html`
- Base template: `templates/base.html` with includes in `templates/includes/` (topbar, header, footer)
- All list views use filter-btn links with query parameters (e.g., `?type=scopus`, `?category=seminar`)

### URL Naming Convention

All apps follow the pattern: `<model>_list` and `<model>_detail` with slug-based detail URLs.
Examples: `center_list`, `center_detail`, `laboratory_list`, `laboratory_detail`, `news_list`, `news_detail`.

### Static Files

- CSS: `static/css/style.css` — single file with CSS custom properties (--primary, --accent, etc.)
- JS: `static/js/` — minimal, inline menu toggle in base.html
- Images: `static/images/`
- Media uploads: `media/` (served in DEBUG mode)

### Admin

All model admins use `TranslationAdmin` from modeltranslation. Slugs are auto-populated from the Uzbek name field. Labs use inline editors for Equipment and Staff.
