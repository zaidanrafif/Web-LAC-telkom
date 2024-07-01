from django.db import models


# Create your models here.

class Passage(models.Model):
    text = models.TextField()


class Question(models.Model):
    passage = models.ForeignKey(Passage, on_delete=models.CASCADE)
    text = models.CharField(max_length=225)


class Question2(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=225)

