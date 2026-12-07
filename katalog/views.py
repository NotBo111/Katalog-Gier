from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse(
        "<h1>Witaj w Katalogu Gier</h1>"
        "<p>Aplikacja Django działa poprawnie.</p>"
    )