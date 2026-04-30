from django.db import models
from django.contrib.auth.models import User

DAYS = [('Monday','Monday'),('Tuesday','Tuesday'),('Wednesday','Wednesday'),
        ('Thursday','Thursday'),('Friday','Friday'),('Saturday','Saturday'),('Sunday','Sunday')]

MEAL_TYPES = [('Breakfast','Breakfast'),('Lunch','Lunch'),('Dinner','Dinner')]

class MealPlan(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    week_start_date = models.DateField()

class MealPlanEntry(models.Model):
    meal_plan = models.ForeignKey(MealPlan, on_delete=models.CASCADE)
    day_of_week = models.CharField(max_length=10, choices=DAYS)
    meal_type = models.CharField(max_length=10, choices=MEAL_TYPES)
    recipe_name = models.CharField(max_length=200)