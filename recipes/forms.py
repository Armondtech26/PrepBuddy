from django import forms
from django.forms import inlineformset_factory
from .models import Recipe, RecipeIngredient, Ingredient

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'description', 'instructions', 'prep_time', 'difficulty', 'servings']

class RecipeIngredientForm(forms.ModelForm):
    ingredient_name = forms.CharField(max_length=100, required=False, label="Ingredient")

    class Meta:
        model = RecipeIngredient
        fields = ['ingredient_name', 'quantity', 'unit']

    def save(self, commit=True):
        name = self.cleaned_data.get('ingredient_name')
        if name:
            ingredient, _ = Ingredient.objects.get_or_create(name=name)
            self.instance.ingredient = ingredient
        return super().save(commit)

IngredientFormSet = inlineformset_factory(
    Recipe, RecipeIngredient,
    form=RecipeIngredientForm,
    extra=10,
    can_delete=True
)