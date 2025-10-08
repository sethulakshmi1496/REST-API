from django.http import Http404
from django.shortcuts import render

# Create your views here.
from app1.models import Recipe,Review
from app1.serializers import RecipeSerializer,UserSerializer,ReviewSerializer
from rest_framework import  viewsets
from rest_framework.permissions import IsAuthenticated



class RecipeAPIView(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated,]
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer

from  django.contrib.auth.models import User
class UserAPIView(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class ReviewAPIView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated,]
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def perform_create(self, serializer):
      serializer.save(user=self.request.user)



from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
class LogoutAPIView(APIView):
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'msg':"logout successfully"},status=status.HTTP_200_OK)
from  django.db.models import Q
class SearchAPIView(APIView):
    def get(self,request):
        query=self.request.query_params.get('search')
        if query:
            recipes=Recipe.objects.filter(Q(recipe_name__icontains=query)|Q(instructions__icontains=query)|Q(recipe_cuisine__icontains=query)
                                        |Q(recipe_ingredients__icontains=query)|Q(meal_type =query))
            if not recipes.exists():
                return Response({'msg': "no search results"}, status=status.HTTP_204_NO_CONTENT)
            b=RecipeSerializer(recipes,many=True)
            return Response(b.data,status=status.HTTP_200_OK)
        else:
            return Response({'msg': "no search results"}, status=status.HTTP_204_NO_CONTENT)
class AllReviews(APIView):
    def get_object(self,pk):
        try:
            return Recipe.objects.get(id=pk)
        except:
            raise Http404
    def get(self,request,id):
        s=self.get_object(id)
        r=Review.objects.filter(recipe_name=s)
        rev=ReviewSerializer(r,many=True)
        return Response(rev.data,status=status.HTTP_200_OK)
# class AddComment(viewsets.ModelViewSet):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializer
#     def perform_create(self, serializer):
#         serializer.save(user=self.request.user)