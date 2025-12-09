from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from aniApp import views
urlpatterns = [
    path("home/", views.home, name="home"),
    path("table/", views.table, name="table"),
    path("category/<title>", views.category, name="category"),
    path("detail/", views.detail, name="detail"),
    path("editPassword/", views.editPassword, name="editPassword"),
    path("editProfile/", views.editProfile, name="editProfile"),
    path("model/", views.model, name="model"),
    path("animalCloud/", views.animalCloud, name="animalCloud"),
    path("login/", views.login, name="login"),
    path("register/", views.register, name="register"),
    path("logOut/", views.logOut, name="logOut"),
]