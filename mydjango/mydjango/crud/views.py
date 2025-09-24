from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.views import View

from .forms import PostForm


class SuccessView(View):
    def get(self, request: HttpRequest):
        return HttpResponse("Success")


class CreatePostView(View):
    def get(self, request: HttpRequest):
        form = PostForm()
        context = {
            "form": form
        }
        return render(request, "crud/post_form.html", context)
    
    def post(self, request: HttpRequest):
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("success")
        else:
            context = {
                "form": form
            }
            return render(request, "crud/post_form.html", context)
