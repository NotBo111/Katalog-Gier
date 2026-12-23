from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(
        request,
        "katalog/home.html",
    )

def game_list(request):
    games = [
        {
            "title": "Cyberpunk 2077",
            "developer": "CD Projekt Red",
            "release_year": 2020,
            "platforms": ["PC", "PlayStation 4", "Xbox One", "Stadia"],
            "dostępność": "Dostępna",
        },
        {
            "title": "Wiedźmin 3: Dziki Gon",
            "developer": "CD Projekt Red",
            "release_year": 2015,
            "platforms": ["PC", "PlayStation 4", "Xbox One", "Nintendo Switch"],
            "dostępność": "Niedostępna",
        },
        {
            "title": "Red Dead Redemption 2",
            "developer": "Rockstar Games",
            "release_year": 2018,
            "platforms": ["PlayStation 4", "Xbox One", "PC"],
            "dostępność": "Dostępna",
        },
        {
            "title": "Dark Souls III",
            "developer": "FromSoftware",
            "release_year": 2016,
            "platforms": ["PC", "PlayStation 4", "Xbox One"],
            "dostępność": "Dostępna",
        }
    ]

    context = {
        "games": games,
    }

    return render(
        request,
        "katalog/game_list.html",
        context,
    )

def developer_list(request):
    return render(
        request,
        "katalog/developer_list.html",
    )

def contact(request):
    return render(
        request,
        "katalog/contact.html",
    )