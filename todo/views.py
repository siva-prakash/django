from django.shortcuts import render
from django import forms

# Create your views here.
list = ["Buy groceries", "Walk the dog", "Read a book"]


class TodoForm(forms.Form):
    task = forms.CharField(label="Add a new task")
    priority = forms.IntegerField(label="Priority", min_value=1, max_value=5)


def index(request):

    return render(request, "todo/index.html", {"list": list})


def add(request):

    if request.method == "POST":
        form = TodoForm(request.POST)

        if form.is_valid():

            task = form.cleaned_data['task']
            list.append(task)
        else:
            return render(request, "todo/add.html", {"form": form})

    return render(request, "todo/add.html", {"form": TodoForm()})
