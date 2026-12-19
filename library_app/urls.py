from django.urls import path
from . import views

urlpatterns = [
    path("", views.bookshelf, name="bookshelf"),
    path("delete/<int:pk>", views.delete_book, name="delete_book"),
]