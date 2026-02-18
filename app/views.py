from django.shortcuts import render
from django.http import JsonResponse
from .models import Student
import json
from django.views.decorators.csrf import csrf_exempt

# Create your views here.


# GET - List students

def get_students(request):
    students = list(Student.objects.values())
    return JsonResponse(students, safe=False)


# POST - Create student
@csrf_exempt
def create_student(request):
    if request.method == "POST":
        data = json.loads(request.body)
        student = Student.objects.create(
            name=data['name'],
            age=data['age'],
            email=data['email']
        )
        return JsonResponse({"message": "Student created"}, status=201)

@csrf_exempt
# PUT - Update student
def update_student(request, id):
    if request.method == "PUT":
        data = json.loads(request.body)
        student = Student.objects.get(id=id)
        student.name = data['name']
        student.age = data['age']
        student.email = data['email']
        student.save()
        return JsonResponse({"message": "Student updated"})

@csrf_exempt
# DELETE - Delete student
def delete_student(request, id):
    if request.method == "DELETE":
        student = Student.objects.get(id=id)
        student.delete()
        return JsonResponse({"message": "Student deleted"})

