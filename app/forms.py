from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'age']



 
# CUSTUM VALIDATION EXAMPLE
# class StudentForm(forms.ModelForm):
#     class Meta:
#         model = Student
#         fields = ['name', 'email', 'age']

#     def clean_age(self):
#         age = self.cleaned_data.get('age')
#         if age < 18:
#             raise forms.ValidationError("Age must be 18 or above")
#         return age
   
# # MODEL FORM
# class StudentForm(forms.ModelForm):
#     class Meta:
#         model = Student
#         fields = '__all__' 
