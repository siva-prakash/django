from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def index(request):
    return render(request, 'facebook/webpage.html')


def a(request):
    return HttpResponse("Hello, world. You're at the Facebook index.")


def Adityapandeydev(request):
    return HttpResponse("Hello, world. You're at the siva index.")


def index_with_name(request, name):
    return render(request, 'facebook/greet.html', {"name": name.capitalize()})
