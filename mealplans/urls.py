from django.urls import path
from . import views

urlpatterns = [
    path('', views.MealPlanListView.as_view(), name='mealplan-list'),
    path('<int:pk>/', views.MealPlanDetailView.as_view(), name='mealplan-detail'),
    path('new/', views.MealPlanCreateView.as_view(), name='mealplan-create'),
    path('<int:pk>/delete/', views.MealPlanDeleteView.as_view(), name='mealplan-delete'),
    path('<int:pk>/shopping-list/', views.shopping_list, name='shopping-list'),
    path('<int:pk>/add-meal/', views.add_meal_entry, name='add-meal-entry'),
    path('<int:pk>/remove-meal/<int:entry_pk>/', views.remove_meal_entry, name='remove-meal-entry'),
]