from django import forms
from .models import User

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        
# class AnswerEssayForm(forms.ModelForm):
#     class Meta:
#         model = AnswerEssay
#         fields = ['text']
