from django.urls import path

from . import views

app_name = "showrooms"

urlpatterns = [
    path("", views.home, name="home"),
]
