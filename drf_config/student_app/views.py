# from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view


from .api_exceptions import StudentNotFoundException
from .models import Student
from rest_framework import status, request
from rest_framework.response import Response
from .student_serializer import StudentSerializer
# from django.http import HttpResponse
# from drf_config.student_app.models import Student
# Create your views here.
@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def student_view(request):
    if request.method=='POST':
        data=request.data
        # student = Student.objects.create()-we wont do this our framework creates the object
        student_serializer=StudentSerializer(data=data)
        if student_serializer.is_valid():
            student_serializer.save()
            return Response(student_serializer.data)
        else:
            return Response(student_serializer.errors)
    else:
        return Response({"message":"method not allowed"})


@api_view(['PUT'])
def update_student(request,id):
    student_object=Student.objects.get(id=id)
    student_serializer=StudentSerializer(
        student_object,request.data)
    if student_serializer.is_valid():
        student_serializer.save()
        return Response({"message":"data Updated Successfully",
                         "new data":student_serializer.data})
    return Response(student_serializer.errors)
# print(request.data)
@api_view(['DELETE'])
def delete_by_id(request,id):
    student_object=Student.objects.get(id=id)
    if student_object is not None:
        student_object.delete()
        return Response({"message":"student Deleted Successfully",})
    return Response({"message":"invalid id is given",})

@api_view(['GET'])
def view_all_student(request):
     student_objects = Student.objects.all()
     serializer = StudentSerializer(student_objects, many=True)
     return Response(serializer.data)

@api_view(['GET'])
def view_by_id(request, id):

    try:
        serializer = None

        try:
            data = Student.objects.get(id=id)

            if data.id != id:
                raise StudentNotFoundException()

        except StudentNotFoundException as e:
            return Response({"message": e.default_detail})

        if data is not None:
            serializer = StudentSerializer(data)
            return Response(serializer.data)

        return Response({"message": "invalid id is given"})

    except StudentNotFoundException as e:
        return Response({"message": e.default_detail})

    except Exception as e:
        return Response(e.args)