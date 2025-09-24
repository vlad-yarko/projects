from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.loginPage, name="my_login"),
    path("register/", views.registerUser, name="my_register"),
    path("logout/", views.logoutUser, name="my_logout"),
    path("protected/", views.protected, name="protected")
]
