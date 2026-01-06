from django.urls import path
from unicodedata import name

from .views import TemplateView, ListView

urlpatterns = [
    path("", TemplateView.as_view(), name="main"),
    path("", ListView.as_view(), name="list")
]
