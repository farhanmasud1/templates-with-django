from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def say_hi(request):
    # return HttpResponse("Hello World, Welcome to Django")
    context = {
        "name": "Farhan Masud Nayem", 
        "age": 22
    }
    return render(request, "hello.html", context)


def temperature(request):
    context = {
        "location": "Dhaka", 
        "temp": 60
    }
    return render(request, "temperature.html", context)


def loop_demo(request):
    context = {
        "fruits": ["Apple", "Banana", "Orange", "Mango"],
        "countries": [
            {"name": "Bangladesh", "capital": "Dhaka"},
            {"name": "India", "capital": "Delhi"},
            {"name": "Pakistan", "capital": "Islamabad"},
        ],
    }
    return render(request, "loop.html", context)

def home(request):
    context = {
        "name": "Farhan Masud Nayem",
        "year": 5,
        "projects": 25,
        "clients": 30
    }
    return render(request, "home.html", context)


def about(request):
    context = {
        "backend": ["Python", "Django", "Flask", "FastAPI"],
        "frontend": ["HTML", "CSS", "JavaScript", "React", "Vue", "Angular"]
    }
    return render(request, "about.html", context)


def contact(request):
    return render(request, "contact.html")


def projects(request):
    return render(request, "projects.html")
