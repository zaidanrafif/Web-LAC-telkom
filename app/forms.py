# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
# from .models import CustomUser
from .models import VoiceNote
from django.contrib.auth.models import User
from .models import UserProfile
from .models import User

# class CustomUserCreationForm(UserCreationForm):
#     email = forms.EmailField(required=True)

#     class Meta:
#         model = CustomUser
#         fields = ('username', 'email', 'password1', 'password2')

class VoiceNoteForm(forms.ModelForm):
    class Meta:
        model = VoiceNote
        fields = ['title', 'audio_file']



class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')

        
# class AnswerEssayForm(forms.ModelForm):
#     class Meta:
#         model = AnswerEssay
#         fields = ['text']
