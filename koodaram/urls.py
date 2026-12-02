"""
URL configuration for koodaram project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

import os

from django.conf import settings
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse, JsonResponse
from django.urls import include, path, re_path
from django.views.static import serve

from koodaram_app.sitemap import (
    ActivitySitemap,
    BlogSitemap,
    CampingPackageSitemap,
    StaticViewSitemap,
)

handler404 = "koodaram_app.views.page_not_found"

sitemaps = {
    "static": StaticViewSitemap,
    "blog": BlogSitemap,
    "camping_package": CampingPackageSitemap,
    "activity": ActivitySitemap,
}


# Render health check
def health_check(request):
    return JsonResponse({"status": "ok"})


# Robots.txt
def robots_txt(request):
    file_path = os.path.join(settings.BASE_DIR, "koodaram", "robots.txt")
    with open(file_path, "r") as file:
        return HttpResponse(file.read(), content_type="text/plain")


urlpatterns = [
    path("", include("koodaram_app.urls")),

    # Health check URL
    path("health/", health_check, name="health_check"),

    path("robots.txt", robots_txt),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),

    # Serve media files even when DEBUG is False
    re_path(
        r"^media/(?P<path>.*)$",
        serve,
        {"document_root": settings.MEDIA_ROOT},
    ),
]