# CareScope Intelligence Codebase Deep Dive

This guide explains how the Django CareScope Intelligence application is structured, how data flows through it, and which files matter when you want to add features or debug.

## What CareScope Intelligence Does

**CareScope Intelligence** is a UK care home discovery and intelligence platform that helps families, healthcare professionals, and industry analysts find and evaluate residential care facilities across England. It showcases a searchable directory of care homes with detailed profiles, regulatory data, and location-based browsing.

### User Journey

1. **Discovery** – Visitors land on homepage (`/`) featuring:
   - Hero section with value proposition and CTA
   - Regional navigation grid (North East, South East, London, etc.)
   - Featured care homes (randomly selected, server-side rendered)
   - Contact modal for demo requests

2. **Geographic Drill-Down** – Users browse hierarchically:
   - **Regions** (`/regions/[region_slug]/`) → Shows counties in that region (e.g., "North East" → Durham, Northumberland)
   - **Counties** (`/residential-care/[county_slug]/`) → Lists towns with care home counts
   - **Towns** (`/residential-care/[county_slug]/[town_slug]/`) → Displays individual care home cards with full details

3. **Care Home Details** – Each facility card shows:
   - Name, address, contact info
   - Service types (residential, nursing, mixed care)
   - CQC ratings and inspection data
   - Detailed profile modal with operational info
   - Direct contact links (phone, email, website)

4. **Auxiliary Features**:
   - **Pricing Calculator** (`/pricing-calculator/`) – Estimate care costs with PDF export
   - **Demo Portal** (`/demo/`, `/carehome/`) – Sandboxed UI previews with mock data
   - **About Page** (`/about/`) – Company info and mission statement
   - **Contact Form** – Lead capture via Django email service

5. **SEO & Discoverability**:
   - Dynamic sitemap generation from live database data
   - Structured data (Schema.org) for local business listings
   - Region/county/town-specific meta tags and breadcrumbs
   - Clean, SEO-friendly slugs for all locations and facilities

### File Structure Overview

```
carescope/
├── config/                          # Django settings and configuration
│   ├── __init__.py
│   ├── settings/                     # Environment-specific settings
│   │   ├── __init__.py
│   │   ├── base.py                   # Base settings (installed apps, middleware, etc.)
│   │   ├── development.py             # Development environment settings
│   │   ├── production.py              # Production environment settings
│   │   └── testing.py                # Test environment settings
│   ├── urls.py                       # Root URL configuration
│   ├── wsgi.py                       # WSGI application
│   └── asgi.py                       # ASGI application
│
├── apps/                             # Django apps (modular functionality)
│   ├── care_homes/                    # Core care home management
│   │   ├── __init__.py
│   │   ├── admin.py                   # Django admin configuration
│   │   ├── apps.py                    # App configuration
│   │   ├── forms.py                   # Forms for care home data
│   │   ├── managers.py                # Custom model managers
│   │   ├── migrations/                # Database migrations
│   │   ├── models.py                  # Care home models (fat models pattern)
│   │   ├── serializers.py              # DRF serializers
│   │   ├── urls.py                   # App-specific URLs
│   │   ├── views.py                  # Views (CBVs preferred)
│   │   ├── filters.py                 # Django-filter configurations
│   │   └── tests/                    # Test suite
│   │       ├── __init__.py
│   │       ├── test_models.py
│   │       ├── test_views.py
│   │       └── test_forms.py
│   │
│   ├── locations/                     # Geographic location management
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py                  # Region, County, Town models
│   │   ├── managers.py                # Location query managers
│   │   ├── migrations/
│   │   ├── urls.py
│   │   ├── views.py                  # Region/county/town views
│   │   └── tests/
│   │
│   ├── contact/                       # Contact form and lead management
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── forms.py                   # Contact form validation
│   │   ├── models.py                  # Contact, Lead models
│   │   ├── urls.py
│   │   ├── views.py                  # Contact form handling
│   │   ├── tasks.py                  # Celery tasks for email sending
│   │   └── tests/
│   │
│   ├── pricing/                       # Pricing calculator functionality
│   │   ├── __init__.py
│   │   ├── forms.py                   # Calculator form
│   │   ├── models.py                  # Pricing data models
│   │   ├── utils.py                   # PDF generation utilities
│   │   ├── urls.py
│   │   ├── views.py                  # Calculator views
│   │   └── tests/
│   │
│   ├── seo/                          # SEO and metadata management
│   │   ├── __init__.py
│   │   ├── managers.py                # Sitemap managers
│   │   ├── models.py                  # SEO metadata models
│   │   ├── utils.py                   # SEO utilities (slugs, meta tags)
│   │   ├── views.py                  # Sitemap and robots.txt views
│   │   └── templatetags/             # Custom template tags
│   │       ├── __init__.py
│   │       └── seo_tags.py
│   │
│   └── common/                        # Shared utilities and components
│       ├── __init__.py
│       ├── context_processors.py       # Global template context
│       ├── middleware.py              # Custom middleware
│       ├── mixins.py                 # View mixins
│       ├── utils.py                  # General utilities
│       └── validators.py             # Custom validators
│
├── templates/                        # Django templates
│   ├── base.html                    # Base template with inheritance
│   ├── includes/                    # Reusable template fragments
│   │   ├── header.html
│   │   ├── footer.html
│   │   ├── contact_modal.html
│   │   └── care_home_card.html
│   ├── pages/                       # Page-specific templates
│   │   ├── home.html
│   │   ├── about.html
│   │   ├── demo.html
│   │   └── pricing_calculator.html
│   ├── care_homes/                  # Care home templates
│   │   ├── care_home_list.html
│   │   ├── care_home_detail.html
│   │   ├── region_list.html
│   │   ├── county_list.html
│   │   └── town_list.html
│   ├── 404.html                    # Custom 404 page
│   ├── 500.html                    # Custom 500 page
│   └── robots.txt                   # SEO robots.txt
│
├── static/                           # Static files (CSS, JS, images)
│   ├── css/
│   │   ├── main.css                  # Main stylesheet
│   │   ├── components.css             # Component-specific styles
│   │   └── themes.css               # Dark/light theme variables
│   ├── js/
│   │   ├── main.js                   # Main JavaScript bundle
│   │   ├── contact.js                # Contact form handling
│   │   ├── calculator.js             # Pricing calculator logic
│   │   └── utils.js                 # Utility functions
│   ├── images/
│   │   ├── carescopelogo.png
│   │   ├── carehome1-7.jpg
│   │   └── logos/
│   └── fonts/
│       └── inter.woff2
│
├── media/                            # User-uploaded media files
│   └── uploads/
│
├── locale/                           # Internationalization
│   └── en/
│       └── LC_MESSAGES/
│           ├── django.po
│           └── django.mo
│
├── requirements/                     # Python dependencies
│   ├── base.txt                     # Base requirements
│   ├── development.txt               # Development dependencies
│   ├── production.txt                # Production dependencies
│   └── testing.txt                   # Testing dependencies
│
├── scripts/                         # Operational utilities
│   ├── check_db_connections.py       # Database connectivity checker
│   ├── migrate_data.py               # Data migration scripts
│   └── deploy.sh                    # Deployment script
│
├── docs/                            # Documentation
│   ├── codebase-deep-dive.md       # This file
│   ├── API_DOCUMENTATION.md          # API documentation
│   └── DEPLOYMENT_GUIDE.md          # Deployment instructions
│
├── tests/                           # Project-wide tests
│   ├── __init__.py
│   ├── conftest.py                  # pytest configuration
│   ├── integration/                  # Integration tests
│   └── performance/                 # Performance tests
│
├── .env.example                     # Environment variables template
├── .gitignore                       # Git ignore rules
├── manage.py                        # Django management script
├── pytest.ini                      # pytest configuration
├── docker-compose.yml               # Docker development environment
├── Dockerfile                       # Production Docker configuration
├── gunicorn.conf.py                # Gunicorn configuration
└── README.md                        # Project README
```

### Data Flow Summary

```
PostgreSQL Database (care_homes, locations, contacts)
    ↓
Django ORM (models.py, custom managers)
    ↓
Views (CBVs with proper context)
    ↓
Templates (Django template inheritance)
    ↓
User interactions (forms, AJAX requests)
    ↓
API endpoints (DRF ViewSets)
    ↓
Background tasks (Celery for emails, PDFs)
```

## 1. Stack & Runtime Signals
- **Runtime**: Django 4.2+ on Python 3.11+ with PostgreSQL 14+ (`requirements/base.txt:1`).
- **Core scripts**: `python manage.py runserver|migrate|test|collectstatic` (`manage.py:1`).
- **UI framework**: Bootstrap 5 + custom CSS, Django templates, htmx for dynamic interactions (`requirements/base.txt:15`).
- **Task queue**: Celery with Redis for background tasks (`requirements/base.txt:25`).
- **API framework**: Django REST Framework for API endpoints (`requirements/base.txt:20`).

## 2. Directory & Module Map
| Area | What lives there | Notes |
| --- | --- | --- |
| `config/` | All Django settings, URL configuration, WSGI/ASGI apps | Environment-specific settings follow Django best practices. |
| `apps/` | Modular Django apps (care_homes, locations, contact, pricing, seo) | Each app follows Django conventions with proper structure. |
| `templates/` | All Django templates with inheritance hierarchy | Uses `base.html` as parent, `includes/` for reusable fragments. |
| `static/` | CSS, JavaScript, images, fonts | Organized by file type, served via Whitenoise in production. |
| `requirements/` | Python dependencies by environment | Split into base, development, production, testing files. |
| `scripts/` | Operational utilities and deployment helpers | Database checks, data migrations, deployment automation. |
| `tests/` | Project-wide test suite with pytest | Integration and performance tests alongside app-specific tests. |

## 3. Data & Model Layer

### 3.1 Model Architecture
- **Fat Models Pattern**: Business logic lives in models (`apps/care_homes/models.py:1`)
- **Custom Managers**: Efficient query methods (`apps/care_homes/managers.py:1`)
- **Proper Relationships**: Foreign keys, many-to-many with proper related_name
- **Meta Options**: verbose_name, ordering, indexes for performance

### 3.2 Key Models
```python
# apps/care_homes/models.py
class CareHome(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    service_types = models.ManyToManyField(ServiceType)
    cqc_rating = models.CharField(max_length=10)
    # ... other fields
    
    objects = CareHomeManager()  # Custom manager
    
    class Meta:
        verbose_name = "Care Home"
        verbose_name_plural = "Care Homes"
        ordering = ['name']

# apps/locations/models.py
class Region(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

class County(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

class Town(models.Model):
    county = models.ForeignKey(County, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
```

### 3.3 Query Optimization
- **select_related()** for foreign key relationships
- **prefetch_related()** for many-to-many and reverse relationships
- **only()** and **defer()** for field-specific queries
- **Custom managers** for common query patterns
- **Database indexes** on frequently queried fields

## 4. URL Architecture & View Patterns

### 4.1 URL Configuration
```python
# config/urls.py
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.care_homes.urls')),
    path('regions/', include('apps.locations.urls')),
    path('pricing-calculator/', include('apps.pricing.urls')),
    path('contact/', include('apps.contact.urls')),
    path('sitemap.xml', sitemap_view),
    path('robots.txt', robots_view),
]
```

### 4.2 View Patterns
- **Class-Based Views**: ListView, DetailView, CreateView for standard CRUD
- **Custom Mixins**: Common functionality shared across views
- **Proper Context**: Explicit context data in get_context_data()
- **Error Handling**: get_object_or_404(), try/except blocks

### 4.3 Route Examples
```python
# apps/care_homes/urls.py
app_name = 'care_homes'
urlpatterns = [
    path('', views.CareHomeListView.as_view(), name='list'),
    path('<slug:slug>/', views.CareHomeDetailView.as_view(), name='detail'),
    path('api/', include(router.urls)),  # DRF ViewSet
]

# apps/locations/urls.py
app_name = 'locations'
urlpatterns = [
    path('', views.RegionListView.as_view(), name='regions'),
    path('<slug:region_slug>/', views.CountyListView.as_view(), name='counties'),
    path('<slug:region_slug>/<slug:county_slug>/', views.TownListView.as_view(), name='towns'),
]
```

## 5. API Layer (Django REST Framework)

### 5.1 Serializers
```python
# apps/care_homes/serializers.py
class CareHomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareHome
        fields = '__all__'
        depth = 1  # Handle foreign keys
        
class CareHomeDetailSerializer(CareHomeSerializer):
    # Additional fields for detailed view
    pass
```

### 5.2 ViewSets
```python
# apps/care_homes/views.py
class CareHomeViewSet(viewsets.ModelViewSet):
    queryset = CareHome.objects.all()
    serializer_class = CareHomeSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['service_types', 'cqc_rating']
    search_fields = ['name', 'address']
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        # Return random featured care homes
        pass
```

### 5.3 Authentication & Permissions
- **TokenAuthentication**: For API access
- **SessionAuthentication**: For web interface
- **IsAuthenticated**: Basic permission requirement
- **DjangoModelPermissions**: Object-level permissions

## 6. Template System & UI

### 6.1 Template Inheritance
```html
<!-- templates/base.html -->
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}CareScope Intelligence{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'css/main.css' %}">
</head>
<body>
    {% include 'includes/header.html' %}
    
    <main class="main-container">
        {% block content %}{% endblock %}
    </main>
    
    {% include 'includes/footer.html' %}
    
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### 6.2 Component Templates
```html
<!-- templates/includes/care_home_card.html -->
<div class="care-home-card">
    <h3>{{ care_home.name }}</h3>
    <p>{{ care_home.address }}</p>
    <div class="service-types">
        {% for service_type in care_home.service_types.all %}
            <span class="badge">{{ service_type.name }}</span>
        {% endfor %}
    </div>
    <div class="cqc-rating">
        Rating: {{ care_home.cqc_rating }}
    </div>
    <a href="{% url 'care_homes:detail' care_home.slug %}" 
       class="btn btn-primary">View Details</a>
</div>
```

### 6.3 Custom Template Tags
```python
# apps/seo/templatetags/seo_tags.py
from django import template

register = template.Library()

@register.simple_tag
def get_breadcrumb(care_home):
    # Generate breadcrumb trail
    pass

@register.inclusion_tag('includes/meta_tags.html')
def meta_tags(title, description):
    # Generate SEO meta tags
    pass
```

## 7. Form Handling & Validation

### 7.1 Django Forms
```python
# apps/contact/forms.py
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message', 'region']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        # Custom email validation
        return email
```

### 7.2 Form Processing
```python
# apps/contact/views.py
class ContactView(FormView):
    template_name = 'contact/contact.html'
    form_class = ContactForm
    success_url = '/contact/success/'
    
    def form_valid(self, form):
        contact = form.save()
        # Trigger Celery task for email sending
        send_contact_email.delay(contact.id)
        return super().form_valid(form)
```

## 8. Background Tasks (Celery)

### 8.1 Task Configuration
```python
# apps/contact/tasks.py
from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_contact_email(contact_id):
    contact = Contact.objects.get(id=contact_id)
    send_mail(
        subject=f'Contact from {contact.name}',
        message=contact.message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CONTACT_EMAIL],
    )
```

### 8.2 Celery Configuration
```python
# config/settings/base.py
CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
```

## 9. Admin Interface

### 9.1 Custom Admin
```python
# apps/care_homes/admin.py
@admin.register(CareHome)
class CareHomeAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'cqc_rating', 'is_active']
    list_filter = ['service_types', 'cqc_rating', 'region']
    search_fields = ['name', 'address']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Info', {'fields': ('name', 'address', 'phone')}),
        ('Services', {'fields': ('service_types', 'cqc_rating')}),
    )
```

## 10. Testing Strategy

### 10.1 Test Structure
```python
# apps/care_homes/tests/test_models.py
class TestCareHomeModel(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.care_home = CareHome.objects.create(
            name="Test Care Home",
            address="123 Test Street"
        )
    
    def test_str_method(self):
        self.assertEqual(str(self.care_home), "Test Care Home")
    
    def test_custom_manager(self):
        featured = CareHome.objects.featured()
        self.assertTrue(featured.count() > 0)
```

### 10.2 View Testing
```python
# apps/care_homes/tests/test_views.py
class TestCareHomeViews(TestCase):
    def test_care_home_list_view(self):
        response = self.client.get(reverse('care_homes:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Care Homes')
    
    def test_care_home_detail_view(self):
        care_home = CareHome.objects.create(name="Test Home")
        response = self.client.get(
            reverse('care_homes:detail', args=[care_home.slug])
        )
        self.assertEqual(response.status_code, 200)
```

## 11. SEO & Metadata

### 11.1 SEO Utilities
```python
# apps/seo/utils.py
def generate_care_home_slug(name):
    # Create SEO-friendly slug from care home name
    pass

def get_meta_tags(instance):
    # Generate meta tags for care home/region/county
    pass

def generate_breadcrumbs(instance):
    # Generate breadcrumb trail
    pass
```

### 11.2 Sitemap Generation
```python
# apps/seo/views.py
from django.contrib.sitemaps import Sitemap

class CareHomeSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8
    
    def items(self):
        return CareHome.objects.all()
    
    def location(self, obj):
        return f'/care-homes/{obj.slug}/'
    
    def lastmod(self, obj):
        return obj.updated_at
```

## 12. Static Files & Media

### 12.1 Static File Configuration
```python
# config/settings/base.py
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Production with Whitenoise
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

### 12.2 Media File Configuration
```python
# config/settings/base.py
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## 13. Environment Configuration

### 13.1 Required Environment Variables
```env
# Database
DATABASE_URL=postgresql://user:pass@host:5432/carescope_db

# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@yourdomain.com

# Redis/Celery
CELERY_BROKER_URL=redis://localhost:6379/0

# External APIs
CARE_HOMES_API_KEY=your-api-key
CARE_HOMES_API_BASE_URL=https://api.carehomes.com
```

### 13.2 Environment-Specific Settings
```python
# config/settings/development.py
from .base import *
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# config/settings/production.py
from .base import *
DEBUG = False
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
```

## 14. Deployment Configuration

### 14.1 Docker Configuration
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements/production.txt requirements.txt
RUN pip install -r requirements.txt

COPY . .
RUN python manage.py collectstatic --noinput

EXPOSE 8000
CMD ["gunicorn", "--config", "gunicorn.conf.py", "config.wsgi:application"]
```

### 14.2 Docker Compose
```yaml
# docker-compose.yml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/carescope
    depends_on:
      - db
      - redis
  
  db:
    image: postgres:14
    environment:
      POSTGRES_DB: carescope
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
  
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
  
  celery:
    build: .
    command: celery -A config worker -l info
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/carescope
      - CELERY_BROKER_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
```

## 15. Performance Optimization

### 15.1 Database Optimization
- **Indexes**: Proper database indexes on frequently queried fields
- **Query Optimization**: select_related, prefetch_related usage
- **Connection Pooling**: pgbouncer for production database connections
- **Caching**: Redis for frequently accessed data

### 15.2 Caching Strategy
```python
# config/settings/base.py
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# View caching
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)  # 15 minutes
def care_home_list(request):
    pass
```

### 15.3 Static File Optimization
- **Compressed Static Files**: Whitenoise with gzip compression
- **CDN Integration**: CloudFront or similar for static assets
- **Image Optimization**: Pillow for image processing and optimization

## 16. Security Considerations

### 16.1 Django Security Settings
```python
# config/settings/base.py
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
X_FRAME_OPTIONS = 'DENY'

# CSRF Protection
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
```

### 16.2 Additional Security Measures
- **Environment Variables**: All secrets in environment, never in code
- **Rate Limiting**: Django-ratelimit for API endpoints
- **Input Validation**: Proper form validation and sanitization
- **SQL Injection Prevention**: Django ORM usage only
- **XSS Prevention**: Django template auto-escaping

## 17. Monitoring & Logging

### 17.1 Logging Configuration
```python
# config/settings/base.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

### 17.2 Health Checks
```python
# apps/common/views.py
from django.http import JsonResponse
from django.db import connection

def health_check(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        return JsonResponse({'status': 'healthy'})
    except Exception as e:
        return JsonResponse({'status': 'unhealthy', 'error': str(e)}, status=503)
```

## 18. Development Workflow

### 18.1 Local Development
1. **Setup**: `python -m venv venv && source venv/bin/activate`
2. **Install**: `pip install -r requirements/development.txt`
3. **Migrate**: `python manage.py migrate`
4. **Create Superuser**: `python manage.py createsuperuser`
5. **Load Data**: `python manage.py loaddata fixtures/initial_data.json`
6. **Run Server**: `python manage.py runserver`

### 18.2 Testing
```bash
# Run all tests
pytest

# Run specific app tests
pytest apps/care_homes/tests/

# Run with coverage
pytest --cov=apps --cov-report=html

# Run performance tests
pytest tests/performance/
```

### 18.3 Code Quality
```bash
# Linting
flake8 apps/ config/
black apps/ config/
isort apps/ config/

# Type checking
mypy apps/ config/

# Security check
python manage.py check --deploy
```

## 19. API Documentation

### 19.1 DRF Auto-Documentation
- **Browsable API**: Built-in DRF interface at `/api/`
- **Schema Generation**: OpenAPI/Swagger via drf-spectacular
- **API Versioning**: URL-based versioning (`/api/v1/`)

### 19.2 Endpoint Examples
```
GET /api/v1/care-homes/                    # List all care homes
GET /api/v1/care-homes/featured/           # Get featured care homes
GET /api/v1/care-homes/?search=manchester   # Search care homes
GET /api/v1/locations/regions/              # List all regions
GET /api/v1/locations/counties/?region=north-east  # Get counties in region
POST /api/v1/contact/                       # Submit contact form
```

## 20. Quick Reference: Key Files by Task

| Task | Primary Files |
|------|---------------|
| **Add new model** | `apps/[app]/models.py`, `apps/[app]/admin.py`, create migration |
| **Add new view** | `apps/[app]/views.py`, `apps/[app]/urls.py`, update templates |
| **Modify API** | `apps/[app]/serializers.py`, `apps/[app]/views.py` (ViewSet) |
| **Update templates** | `templates/[app]/`, `templates/includes/` |
| **Change settings** | `config/settings/`, `.env` file |
| **Add form** | `apps/[app]/forms.py`, `apps/[app]/views.py`, template |
| **SEO optimization** | `apps/seo/utils.py`, `apps/seo/views.py`, template tags |
| **Background task** | `apps/[app]/tasks.py`, Celery configuration |
| **Admin customization** | `apps/[app]/admin.py` |
| **Testing** | `apps/[app]/tests/`, `tests/` |
| **Deployment** | `Dockerfile`, `docker-compose.yml`, `scripts/deploy.sh` |

---

**This guide now covers all critical aspects of the CareScope Intelligence Django codebase.** For any unlisted files or edge cases, refer to the file structure overview and grep the codebase for usage examples.