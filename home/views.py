from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, 'home.html')


def gallery(request):
    return render(request, 'gallery.html')


def campus(request):
    return render(request, 'campus.html')


def placement(request):
    return render(request, 'placement.html')


def campuslife(request):
    return render(request, 'campuslife.html')


def login(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')