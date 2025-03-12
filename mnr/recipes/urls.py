
from django.urls import path
from . import views

urlpatterns = [

    path("all_recipes/", views.all_recipes, name="all_recipes"),  # This correctly maps /recipes/all_recipes/
    path("<int:recipes_id>/", views.recipes_details, name="recipes_details"),
]


