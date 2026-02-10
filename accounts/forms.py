from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Patient

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class LoginForm(AuthenticationForm):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['full_name', 'phone_no', 'date_of_birth', 'gender', 'address', 'emergency_contact', 'blood_group']
        widgets = {
        'date_of_birth': forms.DateInput(attrs = {'type': 'date'}),
        'full_name' : forms.TextInput(attrs = {'class': 'form-control'}),
        'phone_no' : forms.TextInput(attrs = {'class': 'form-control'}),
        'address': forms.Textarea(attrs = {'rows': 3 , 'class': 'form-control'}),
        }
