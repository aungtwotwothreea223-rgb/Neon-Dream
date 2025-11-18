from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User

class UserRegisterationForm(UserCreationForm):
    email = forms.EmailField(
        max_length=100,
        widget=forms.EmailInput(attrs={
            'class': 'form-control bg-dark border-0 text-white rounded-0',
            'placeholder': 'Enter your email address'
        })
    )

    phone = forms.CharField(
        max_length=11,
        widget=forms.TextInput(attrs={
            'class': 'form-control bg-dark border-0 text-white rounded-0',
            'placeholder': '09xxxxxxxxx'
        })
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control bg-dark border-0 text-white rounded-0',
            'placeholder': 'Create password'
        })
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control bg-dark border-0 text-white rounded-0',
            'placeholder': 'Confirm password'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control bg-dark border-0 text-white rounded-0',
                'placeholder': 'Enter your username'
            })
        }
