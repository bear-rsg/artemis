from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    # Custom apps
    path('', include('general.urls')),
    path('files/', include('files.urls')),
    path('blog/', include('blog.urls')),
    path('data/', include('researchdata.urls')),
    # Django admin (aka 'manage' aka 'manage data')
    path('manage/', admin.site.urls),
    # Debug Toolbar
    path('__debug__/', include('debug_toolbar.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
