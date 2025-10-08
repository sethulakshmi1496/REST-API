from django.shortcuts import render

# Create your views here.
from books.models import Book
from books.serializers import BookSerializer,UserSerializer
from rest_framework import  viewsets
from rest_framework.permissions import IsAuthenticated



class BookAPIView(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated,]
    queryset = Book.objects.all()
    serializer_class = BookSerializer

from  django.contrib.auth.models import User
class UserAPIView(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer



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
            books=Book.objects.filter(Q(title__icontains=query)|Q(author__icontains=query)|Q(language__icontains=query))
            if not books.exists():
                return Response({'msg': "no search results"}, status=status.HTTP_204_NO_CONTENT)
            b=BookSerializer(books,many=True)
            return Response(b.data,status=status.HTTP_200_OK)
        else:
            return Response({'msg': "no search results"}, status=status.HTTP_204_NO_CONTENT)