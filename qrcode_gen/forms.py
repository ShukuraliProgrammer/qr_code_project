from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from django.contrib.auth.models import User
from .models import Qrcode
class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Ismingiz kiriting'
        }
        )
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Familiyangizni kiriting'
        }
        )
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Emailingizni kiriting'
        }
        )
    )
    username = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Login kiriting'
        }
        )
    )
    
    password1 = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Parolni kiriting'
        }
        )
    )
    password2 = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Passwordni qayta kiriting'
        }
        )
    )
    
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
        
        return user
        
      
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
        
        
class CustomAuthenticationForm(AuthenticationForm):
        
    username = forms.CharField(
        widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Loginni kiriting'
        }
        )
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Parolni kiriting'
        }
        )
    )
    
    
    
    
    
    
class QrcodeForm(forms.ModelForm):
    content = forms.CharField(
    widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Loginni kiriting'
        }
        )
    )
    class Meta:
        model = Qrcode
        fields = ['qr_type', 'content', 'color']
    