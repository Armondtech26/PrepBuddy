from django import forms

DAYS = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
MEALS = ['Breakfast', 'Lunch', 'Dinner']

class MealPlanDayForm(forms.Form):
    day = forms.ChoiceField(choices=[(d, d) for d in DAYS])
    breakfast = forms.CharField(max_length=200, required=False, label='Breakfast')
    lunch = forms.CharField(max_length=200, required=False, label='Lunch')
    dinner = forms.CharField(max_length=200, required=False, label='Dinner')