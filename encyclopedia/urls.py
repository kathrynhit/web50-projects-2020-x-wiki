from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/", views.wiki_search, name="wiki_search"),
    path("add", views.add, name="add"),
    path("my_entry", views.my_entry, name="my_entry"),
    path("edit_page/<str:name>", views.edit_page, name="edit_page"),
    path("add_edit", views.add_edit, name="add_edit"),
    path("random_entry", views.random_entry, name="random_entry"),
    path("wiki/<str:name>", views.wikientry, name="wikientry")
]
