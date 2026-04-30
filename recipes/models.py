from django.db import models
from django.contrib.auth.models import User

class Recipe(models.Model):
    DIFFICULTY = [('Easy','Easy'),('Medium','Medium'),('Hard','Hard')]
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    instructions = models.TextField()
    prep_time = models.IntegerField()
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY)
    servings = models.IntegerField(default=4)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)

class Ingredient(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class RecipeIngredient(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    quantity = models.CharField(max_length=50)
    unit = models.CharField(max_length=50)