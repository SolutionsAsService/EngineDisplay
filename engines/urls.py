from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("car", views.engine, {"eid": "car"}, name="car"),
    path("diesel", views.engine, {"eid": "diesel"}, name="diesel"),
    path("aircraft", views.engine, {"eid": "aircraft"}, name="aircraft"),
    path("about", views.about, name="about"),
]
