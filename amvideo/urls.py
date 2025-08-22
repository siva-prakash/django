from django.urls import path
from . import views
app_name = "amvideo"
urlpatterns = [
    path('', views.index, name='index'),
    path("video/", views.video, name="video"),
    path("addmovie/", views.add, name="add_movie"),
    path("<str:name>/", views.hello, name="hello"),

]
