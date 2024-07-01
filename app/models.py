from django.db import models
from django.contrib.auth.models import User
    
# class Passage(models.Model):
#     text = models.TextField()

# class Question(models.Model):
#     passage = models.ForeignKey(Passage, on_delete=models.CASCADE)
#     text = models.CharField(max_length=255)
#     correct_answer = models.CharField(max_length=255)

# class Option(models.Model):
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     text = models.CharField(max_length=255)
#     is_correct = models.BooleanField(default=False)
    

from django.db import models

class Question(models.Model):
    text = models.CharField(max_length=255)

    def __str__(self):
        return self.text

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=3, choices=[('yes', 'Yes'), ('no', 'No')])
    is_correct = models.BooleanField()

    def __str__(self):
        return f"{self.text} - {self.is_correct}"

class QuestionEssay(models.Model):
    text = models.TextField()

    def __str__(self):
        return self.text[:50]

class AnswerEssay(models.Model):
    question = models.ForeignKey(QuestionEssay, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:50]


class User(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username





