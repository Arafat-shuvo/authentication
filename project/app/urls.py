from django.urls import path
from . import views

urlpatterns = [
    path("", views.register_page, name="register"),
    path("login/", views.login_page, name="login_page"),
    path("home/", views.home_page, name="home_page"),
    path("logout/", views.logout_view, name="logout_view"),
]
