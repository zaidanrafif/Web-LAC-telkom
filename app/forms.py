from django import forms
from .models import User,AnswerEssay

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        
class LoginForm(forms.Form):
    email = forms.EmailField(max_length=254, required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)
        
class AnswerEssayForm(forms.ModelForm):
    class Meta:
        model = AnswerEssay
        fields = ['text']
