from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class DietaryTag(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Allergen(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Recipe(models.Model):
    name = models.CharField(max_length=255)
    cuisine = models.CharField(max_length=255, blank=True, null=True)
    meal_type = models.CharField(max_length=255, blank=True, null=True)
    prep_time = models.IntegerField(help_text="Time in minutes", default=0)
    cook_time = models.IntegerField(help_text="Time in minutes", default=0)
    servings = models.IntegerField(default=1)
    short_description = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    
    ingredients = models.ManyToManyField(Ingredient, related_name='recipes')
    dietary_tags = models.ManyToManyField(DietaryTag, related_name='recipes')
    allergens = models.ManyToManyField(Allergen, related_name='recipes', blank=True)

    def __str__(self):
        return self.name
