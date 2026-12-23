from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("games/", views.game_list, name="game_list"),
    path("developers/", views.developer_list, name="developer_list"),
    path("contact/", views.contact, name="contact"),

]