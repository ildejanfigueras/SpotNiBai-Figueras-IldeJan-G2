from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.http import HttpResponse
from accounts.models import CustomUser

def health(request):
    """Used by the uptime monitor; runs one small database query."""
    CustomUser.objects.exists()
    return HttpResponse("ok")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("spots/", include("spots.urls")),
    path("health/", health, name="health"),
    path("", include("dashboard.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)