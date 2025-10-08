from django.shortcuts import render
from rest_framework.decorators import api_view
from app1.models import Student
from app1.serializers import StudentSerializer
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.status import HTTP_404_NOT_FOUND
from rest_framework.views import APIView


#
# @api_view(['GET','POST'])
# def StudentList(request):
#     if request.method=="GET":
#        s=Student.objects.all()
#        stu=StudentSerializer(s,many=True)
#        return Response(stu.data,status=status.HTTP_200_OK)
#
#     elif request.method=="POST" :
#         s=StudentSerializer(data=request.data)#desrialization-coverts json data into django format
#         if s.is_valid():
#             s.save()
#             return Response(s.data,status=status.HTTP_201_CREATED)
#
#     return Response(s.errors,status=status.HTTP_400_BAD_REQUEST)
#
# #GET BY ID,PUT,DELETE
# @api_view(['GET','PUT','DELETE'])
# def StudentDetail(request,pk):
#     try:
#         s = Student.objects.get(id=pk)
#     except:
#         return Response(status=status.HTTP_404_NOT_FOUND)
#     if request.method=="GET":
#
#         stu=StudentSerializer(s)
#         return Response(stu.data,status=status.HTTP_200_OK)
#
# #Api View for updating a record
#     elif request.method=="PUT":
#         stu = StudentSerializer(s,data=request.data)
#         if stu.is_valid():
#             stu.save()
#             return Response(stu.data,status=status.HTTP_201_CREATED)
#
#     elif request.method=="DELETE":
#         s.delete()
#         return Response( status=status.HTTP_204_NO_CONTENT)

#class based view
# class StudentlistAPIView(APIView):
#     def get(self,request):
#         s=Student.objects.all()
#         stu=StudentSerializer(s,many=True)
#         return Response(stu.data,status=status.HTTP_200_OK)
#     def post(self,request):
#         s = StudentSerializer(data=request.data)
#         if s.is_valid():
#             s.save()
#             return Response(s.data,status.HTTP_201_CREATED)
# from django.http import Http404
# class StudentDetailAPIView(APIView):
#     def get_object(self,pk):
#         try:
#             return Student.objects.get(id=pk)
#         except:
#             raise Http404
#
#     def get(self,request,pk):
#         s=self.get_object(pk)
#         stu=StudentSerializer(s)
#         return Response(stu.data,status=status.HTTP_200_OK)
#
#     def put(self,request,pk):
#         s=self.get_object(pk)
#         stu = StudentSerializer(s, data=request.data)
#         if stu.is_valid():
#             stu.save()
#             return Response(stu.data,status=status.HTTP_201_CREATED)
#
#     def delete(self,request,pk):
#         s = self.get_object(pk)
#         s.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
from rest_framework import mixins,generics
#
# class StudentListAPIView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#       queryset = Student.objects.all()
#       serializer_class = StudentSerializer
#       def get(self,request):
#           return self.list(request)
#       def post(self,request):
#           return self.create(request)
#
#
# class StudentDetailAPIView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#
#     def get(self, request,pk):
#         return self.retrieve(request,pk)
#
#     def put(self, request,pk):
#         return self.update(request,pk)
#
#     def delete(self, request,pk):
#         return self.destroy(request,pk)


# Generic

# class StudentListAPIView(generics.ListCreateAPIView):
#       queryset = Student.objects.all()
#       serializer_class = StudentSerializer
#
# class StudentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
#       queryset = Student.objects.all()
#       serializer_class = StudentSerializer

# viewsets

from rest_framework import  viewsets

class StudentAPIView(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer




















