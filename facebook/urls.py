from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("hello/", views.Adityapandeydev, name="rahu_l"),
    path("<str:name>/", views.index_with_name, name="index_with_name"),
]
