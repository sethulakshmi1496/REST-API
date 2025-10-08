from rest_framework import serializers
from  app1.models import Recipe,Review

class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Recipe
        fields=['recipe_name','recipe_ingredients','instructions','recipe_cuisine','meal_type','created','updated','image']

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model=Review
        fields=['recipe_name','user','rating','comment','created']





from  django.contrib.auth.models import User
class UserSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username','password','email','first_name','last_name']

    def create(self, validated_data):#create() is called after validating json data
        # u=User.objects.create_user(username=validated_data['username'],
        #                            password=validated_data['password'],
        #                            email=validated_data['email'],
        #                            first_name=validated_data['first_name'],
        #                            last_name=validated_data['last_name'])

        u=User.objects.create_user(**validated_data)
        u.save()
        return u
