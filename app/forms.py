from django import forms

class LoginForm(forms.Form):
    name = forms.CharField(help_text='Enter your name', max_length=100)
    password = forms.CharField(help_text='Enter your password', max_length=100)

class RegisterForm(forms.Form):
    name = forms.CharField(help_text='Enter your name', max_length=100)
    password = forms.CharField(help_text='Enter your password', max_length=100)
    checkPassword = forms.CharField(help_text='Enter your password again', max_length=100)
