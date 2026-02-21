from django.shortcuts import render,redirect
from django.http import JsonResponse
from .models import Student
import json
from django.views.decorators.csrf import csrf_exempt
from .forms import StudentForm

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


# PUT - Update student
@csrf_exempt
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


# FORMS

def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_create')
    else:
        form = StudentForm()
    return render(request, 'student_form.html', {'form': form})


# MODELFORM

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_success')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})