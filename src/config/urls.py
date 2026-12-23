"""
URL configuration for hello project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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

from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView, TemplateView

urlpatterns = [
    path("up/", include("up.urls")),
    path("", include("pages.urls")),
    path("ecommerce/", include("ecommerce.urls")), # Agregado, poner en path el endpoint correspondiente
    path("products/", include("products.urls")), # Agregado, poner en path el endpoint correspondiente
    path("analytics/", include("analytics.urls")),
    path("ventas/", include("ventas.urls")),
    path("admin/", admin.site.urls),
    path("about/", TemplateView.as_view(template_name="about.html")), #Recordar que sitios estaticos es mejor ponerlos siempre en URLS
    path("about-us/", RedirectView.as_view(url="/about/")),
    path("forms/", include("forms_test.urls")),
    path("test_templates/", include("test_templates.urls")),
]
if not settings.TESTING:
    urlpatterns = [
        *urlpatterns,
        path("__debug__/", include("debug_toolbar.urls")),
    ]
