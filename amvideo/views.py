from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django import forms
# Create your views here.
movies = ["harrypotter", "avengers", "spiderman", "batman", "superman"]


class MovieForm(forms.Form):
    name = forms.CharField(label="Movie Name", max_length=100)


def index(request):
    return render(request, 'amvideo/index.html')


def hello(request, name):
    return HttpResponse(f"Hello, world. You're at the amvideo hello page.{name.capitalize()}")


def video(request):
    return render(request, 'amvideo/movielist.html', {"movie": movies})


def add(request):
    if request.method == "POST":
        form = MovieForm(request.POST)
        if form.is_valid():
            form_data = form.cleaned_data
            movies.append(form_data["name"])
            # redirect to movie list
            return HttpResponseRedirect(reverse("amvideo:video"))
    else:
        form = MovieForm()  # empty form for GET

    return render(request, 'amvideo/addmovie.html', {"form": form})

    return render(request, 'amvideo/addmovie.html', {"form": MovieForm()})
