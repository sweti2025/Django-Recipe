
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import RecipeVarity

@login_required(login_url="login")
def all_recipes(request):
    all_recipes = RecipeVarity.objects.all()
    return render(request, "all_recipes.html", {"all_recipes": all_recipes})

@login_required(login_url="login")
def recipes_details(request, recipes_id):
    one_recipe = get_object_or_404(RecipeVarity, pk=recipes_id)
    return render(request, "recipes_details.html", {"recipe": one_recipe})
