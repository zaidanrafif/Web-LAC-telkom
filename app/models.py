from django.db import models


# Create your models here.
from django.db import models

# create(register)
from django.contrib.auth.models import User
# Create your models here.

# Soal


class Passage(models.Model):
    text = models.TextField()


class Question(models.Model):
    passage = models.ForeignKey(Passage, on_delete=models.CASCADE)
    text = models.CharField(max_length=225)

class VoiceNote(models.Model):
    title = models.CharField(max_length=100)
    audio_file = models.FileField(upload_to='voice_notes/')
    
    def __str__(self):
        return self.title

class Question2(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=225)


class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=250)
    is_correct = models.BooleanField(default=False)

# Test
class Title(models.Model):
    text = models.CharField(max_length=225)


class Duration(models.Model):
    title = models.ForeignKey(Title, on_delete=models.CASCADE)
    duration = models.IntegerField()

# Register


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
