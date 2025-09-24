from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib import messages
from django.views import View

from .forms import VasyaForm


class HomeView(View):
    def get(self, request: HttpRequest):
        context = {
            
        }
        return render(request, "myforms/home.html", context)


class VasyaView(View):
    def get(self, request: HttpRequest):
        form = VasyaForm()
        context = {
            "form": form
        }
        return render(request, "myforms/vasya.html", context)
    
    def post(self, request: HttpRequest):
        form = VasyaForm(request.POST)
        print(request.POST)
        if form.is_valid():
            messages.info(request, "Success")
            return redirect("home")
        else:
            messages.error(request, "Invalid")
            return render(request, "myforms/vasya.html", {"form": form})
