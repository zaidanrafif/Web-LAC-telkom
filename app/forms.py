# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
# from .models import CustomUser
from .models import VoiceNote

# class CustomUserCreationForm(UserCreationForm):
#     email = forms.EmailField(required=True)

#     class Meta:
#         model = CustomUser
#         fields = ('username', 'email', 'password1', 'password2')

class VoiceNoteForm(forms.ModelForm):
    class Meta:
        model = VoiceNote
        fields = ['title', 'audio_file']