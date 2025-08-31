from django.conf import settings # type: ignore
from django.conf.urls.static import static # type: ignore
from django.urls import path, include # type: ignore
from . import views

app_name = "App"

urlpatterns = [
    path("", views.index, name="index"),


]