from django.db import models
from django.contrib.auth.models import User
class Recipe(models.Model):

    recipe_name = models.CharField(max_length=100, unique=True)
    recipe_ingredients = models.TextField()
    instructions = models.TextField()
    recipe_cuisine = models.CharField(max_length=100)
    meal_type = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='recipe')

    def __str__(self):
        return self.recipe_name

class Review(models.Model):

    recipe_name = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField(blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
