from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.homePage, name="homePage"),
    path("recipepage/", views.ourRecipes, name="ourRecipes"),
    path("contact/", views.contact, name="contactUs"),
]
