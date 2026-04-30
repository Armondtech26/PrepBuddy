from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Recipe, RecipeIngredient
from .forms import RecipeForm, IngredientFormSet

class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

class RecipeListView(LoginRequiredMixin, ListView):
    model = Recipe
    template_name = 'recipes/recipe_list.html'
    def get_queryset(self):
        return Recipe.objects.filter(owner=self.request.user)

class RecipeDetailView(LoginRequiredMixin, DetailView):
    model = Recipe
    template_name = 'recipes/recipe_detail.html'

class RecipeCreateView(LoginRequiredMixin, CreateView):
    form_class = RecipeForm
    template_name = 'recipes/recipe_form.html'
    success_url = reverse_lazy('recipe-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        response = super().form_valid(form)
        formset = IngredientFormSet(self.request.POST, instance=self.object)
        if formset.is_valid():
            formset.save()
        return response

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        if self.request.POST:
            ctx['formset'] = IngredientFormSet(self.request.POST)
        else:
            ctx['formset'] = IngredientFormSet()
        return ctx

class RecipeUpdateView(LoginRequiredMixin, UpdateView):
    model = Recipe
    form_class = RecipeForm
    template_name = 'recipes/recipe_form.html'
    success_url = reverse_lazy('recipe-list')

    def get_queryset(self):
        return Recipe.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        if self.request.POST:
            ctx['formset'] = IngredientFormSet(self.request.POST, instance=self.object)
        else:
            ctx['formset'] = IngredientFormSet(instance=self.object)
        return ctx

    def form_valid(self, form):
        response = super().form_valid(form)
        formset = IngredientFormSet(self.request.POST, instance=self.object)
        if formset.is_valid():
            formset.save()
        return response

class RecipeDeleteView(LoginRequiredMixin, DeleteView):
    model = Recipe
    template_name = 'recipes/recipe_confirm_delete.html'
    success_url = reverse_lazy('recipe-list')

    def get_queryset(self):
        return Recipe.objects.filter(owner=self.request.user)

@login_required
def dashboard(request):
    recipes = Recipe.objects.filter(owner=request.user).order_by('-date_created')[:5]
    return render(request, 'dashboard.html', {'recipes': recipes})