from django.db import models
from django.utils import timezone

# Create your models here.
class RecipeVarity(models.Model):
    RECIPE_TYPE = [
        ('DESSERT', 'Dessert'),
        ('VEGAN', 'Vegan'),
        ('BREAKFAST', 'Breakfast'),
        ('DINNER', 'Dinner'),
        ('BEVERAGE', 'Beverage'),
    ]
    
    title = models.CharField(max_length=50, default="Default Recipe Title")
    thumbnail = models.ImageField(upload_to="recipe_thumbs/")
    description = models.TextField(default="Default recipe description")
    author = models.CharField(max_length=100, default="Unknown")
    created_at = models.DateTimeField(default=timezone.now)
    category = models.CharField(max_length=20, choices=RECIPE_TYPE)

    def __str__(self):
        return self.title
