from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from rest_framework import viewsets
from books.models import Book
from rest_framework.permissions import IsAuthenticated
from books.serializers import BookSerializer,UserSerializer
class BookAPIView(viewsets.ModelViewSet):#get,post,getbyid,put,delete
       #permission_classes=[IsAuthenticated,]
       queryset=Book.objects.all()
       serializer_class = BookSerializer

from django.contrib.auth.models import User

class UserAPIView(viewsets.ModelViewSet):
       queryset = User.objects.all()
       serializer_class = UserSerializer

from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
class LogoutAPIView(APIView):
       #permission_classes=[IsAuthenticated,]
       def get(self,request):
              self.request.user.auth_token.delete() #deletes the token stored in Token table ie already assigned to logged user
              return Response({'msg':"logout successfully"},status=status.HTTP_200_OK)

