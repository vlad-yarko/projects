from django.shortcuts import render 
from django.http import HttpRequest, HttpResponse, Http404, JsonResponse
from django.urls import reverse
from django.utils.html import escape


def handle404(request: HttpRequest, exception):
    return JsonResponse(
        {"error": "Not Found", "message": "loh"},
        status=404
    )
    
    
def my_escape(request: HttpRequest):
    message = "<script>alert('XSS')</script>"
    safe_message = escape(message)
    return HttpResponse(safe_message)
    


def something(request: HttpRequest):
    url = reverse("yep")
    return HttpResponse(url)
