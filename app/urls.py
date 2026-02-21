from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.get_students),
    path('students/create/', views.create_student),
    path('students/update/<int:id>', views.update_student),

    path('studentform/', views.student_create, name='student_create'),
    # path('add/', views.add_student, name='add_student'),


   
]