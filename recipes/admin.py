from django.contrib import admin
from .models import Cuisine, Category, Recipe, Ingredient, UserFavorite, MealPlan

admin.site.register(Cuisine)
admin.site.register(Category)
admin.site.register(Recipe)
admin.site.register(Ingredient)
admin.site.register(UserFavorite)
admin.site.register(MealPlan)
