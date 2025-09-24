from django.urls import path, register_converter

from . import views
from . import convertors


# register_converter(convertors.IntegerConvertor, "integer")


urlpatterns = [
    path("yep", views.something, name="yep"),
    path("escape", views.my_escape, name="my_escape")
]

# path("<integer:integer>", views.convertor, name="integer")
