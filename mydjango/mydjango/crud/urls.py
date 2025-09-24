from django.urls import path

from . import views


urlpatterns = [
    path("success", views.SuccessView.as_view(), name="success"),
    path("create-post", views.CreatePostView.as_view(), name="create-post")
]
