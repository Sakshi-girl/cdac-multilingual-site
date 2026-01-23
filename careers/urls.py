from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("contact/",views.contact),
    path("संपर्क/",views.contact),
    path("switch-language/", views.switch_language),
]
