from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
]

urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('centers/', include('apps.centers.urls')),
    path('research/', include('apps.research.urls')),
    path('laboratories/', include('apps.laboratories.urls')),
    path('projects/', include('apps.projects.urls')),
    path('results/', include('apps.results.urls')),
    path('innovations/', include('apps.innovations.urls')),
    path('cooperation/', include('apps.cooperation.urls')),
    path('services/', include('apps.services.urls')),
    path('news/', include('apps.news.urls')),
    prefix_default_language=True,
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
