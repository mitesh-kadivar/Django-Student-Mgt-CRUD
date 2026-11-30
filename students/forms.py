from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'enrollment_no',
            'name',
            'email',
            'mobile',
            'gender',
            'city',
            'standard',
            'language',
            'department',
            'courses',
            'date_of_birth',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'courses': forms.CheckboxSelectMultiple(),

            'department': forms.Select(),

            'name': forms.TextInput(
                attrs={'placeholder': 'Enter student name'}
            ),

            'mobile': forms.TextInput(
                attrs={'placeholder': 'Enter mobile number'}
            ),
        }