from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, DeleteView
from django.urls import reverse_lazy
from .models import MealPlan, MealPlanEntry
from .forms import MealPlanDayForm

class MealPlanListView(LoginRequiredMixin, ListView):
    model = MealPlan
    template_name = 'mealplans/mealplan_list.html'
    def get_queryset(self):
        return MealPlan.objects.filter(owner=self.request.user)

class MealPlanDetailView(LoginRequiredMixin, DetailView):
    model = MealPlan
    template_name = 'mealplans/mealplan_detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
        ctx['days'] = days
        ctx['form'] = MealPlanDayForm()
        entries = self.object.mealplanentry_set.all()
        schedule = {day: {} for day in days}
        for entry in entries:
            schedule[entry.day_of_week][entry.meal_type] = {'name': entry.recipe_name, 'pk': entry.pk}
        ctx['schedule'] = schedule
        return ctx

class MealPlanCreateView(LoginRequiredMixin, CreateView):
    model = MealPlan
    fields = ['week_start_date']
    template_name = 'mealplans/mealplan_form.html'
    success_url = reverse_lazy('mealplan-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MealPlanDeleteView(LoginRequiredMixin, DeleteView):
    model = MealPlan
    template_name = 'mealplans/mealplan_confirm_delete.html'
    success_url = reverse_lazy('mealplan-list')

    def get_queryset(self):
        return MealPlan.objects.filter(owner=self.request.user)

@login_required
def add_meal_entry(request, pk):
    meal_plan = get_object_or_404(MealPlan, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = MealPlanDayForm(request.POST)
        if form.is_valid():
            day = form.cleaned_data['day']
            for meal_type in ['Breakfast', 'Lunch', 'Dinner']:
                recipe_name = form.cleaned_data[meal_type.lower()]
                if recipe_name:
                    MealPlanEntry.objects.update_or_create(
                        meal_plan=meal_plan,
                        day_of_week=day,
                        meal_type=meal_type,
                        defaults={'recipe_name': recipe_name}
                    )
    return redirect('mealplan-detail', pk=pk)

@login_required
def remove_meal_entry(request, pk, entry_pk):
    meal_plan = get_object_or_404(MealPlan, pk=pk, owner=request.user)
    entry = get_object_or_404(MealPlanEntry, pk=entry_pk, meal_plan=meal_plan)
    if request.method == 'POST':
        entry.delete()
    return redirect('mealplan-detail', pk=pk)

@login_required
def shopping_list(request, pk):
    meal_plan = get_object_or_404(MealPlan, pk=pk, owner=request.user)
    entries = meal_plan.mealplanentry_set.all().order_by('day_of_week', 'meal_type')
    
    days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    grouped_entries = {}
    for day in days:
        day_entries = [e for e in entries if e.day_of_week == day]
        if day_entries:
            grouped_entries[day] = day_entries

    return render(request, 'mealplans/shopping_list.html', {
        'meal_plan': meal_plan,
        'grouped_entries': grouped_entries,
    })