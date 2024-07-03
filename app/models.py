from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# class Passage(models.Model):
#     # text = models.TextField()
#     text_before_blank = models.TextField()
#     text_after_blank = models.TextField()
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

# class Quiz(models.Model):
#     QUESTION_TYPES = [
#         ('MCQ', 'Multiple Choice Question'),
#         ('TF', 'True/False')
#     ]

#     title = models.CharField(max_length=200)
#     text_before_blank = models.TextField()
#     text_after_blank = models.TextField()
#     question_text = models.CharField(max_length=500)
#     question_type = models.CharField(max_length=3, choices=QUESTION_TYPES)
#     options = models.JSONField()
#     correct_option = models.CharField(max_length=100, default='')

#     def __str__(self):
#         return self.title






# class Answer(models.Model):
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     text = models.CharField(max_length=3, choices=[('yes', 'Yes'), ('no', 'No')])
#     is_correct = models.BooleanField()

#     def _str_(self):
#         return f"{self.text} - {self.is_correct}"
# from django.db import models
# from django.core.validators import MinValueValidator, MaxValueValidator

# class Task(models.Model):
#     title = models.CharField(max_length=255, verbose_name="Title", help_text="The title of the task.")
#     level = models.IntegerField(default=0, verbose_name="Level", help_text="The level of the task.")
#     progress = models.IntegerField(
#         default=0,
#         verbose_name="Progress",
#         help_text="The progress of the task in percentage (0-100).",
#         validators=[
#             MinValueValidator(0),
#             MaxValueValidator(100)
#         ]
#     )

    # @property
    # def status(self):
    #     if self.progress == 0:
    #         return "Not in progress"
    #     elif 1 <= self.progress < 99:
    #         return "In progress"
    #     elif self.progress == 100:
    #         return "Complete"
    #     else:
    #         return "Invalid progress"  # This case should theoretically never happen.

    # def _str_(self):
    #     return f"{self.title} ({self.status})"

    # class Meta:
    #     verbose_name = "Task"
    #     verbose_name_plural = "Tasks"
    #     ordering = ['level', 'title']  # Optional: Orders tasks by level then by title

    # from django.core.validators import MinValueValidator, MaxValueValidator

# rom django.db import models

class Kuis(models.Model):
    task = models.IntegerField(verbose_name="Task", help_text="The level of the task")
    text_before_blank = models.TextField(verbose_name="Text Before Blank", help_text="Text before the blank")
    text_after_blank = models.TextField(verbose_name="Text After Blank", help_text="Text after the blank")
    question = models.TextField(verbose_name="Pertanyaan", help_text="Pertanyaan")
    a1 = models.TextField(verbose_name="A1", help_text="Jawaban 1")
    a2 = models.TextField(verbose_name="A2", help_text="Jawaban 2")
    a3 = models.TextField(verbose_name="A3", help_text="Jawaban 3")
    a4 = models.TextField(verbose_name="A4", help_text="Jawaban 4")
    correct_option = models.TextField(verbose_name="Correct Option", help_text="Jawaban yang benar")
    progress = models.IntegerField(
        default=0,
        verbose_name="Progress",
        help_text="The progress of the task in percentage (0-100).",
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    def __str__(self):
        return f"Kuis {self.task}"

class Answer(models.Model):
    kuis = models.ForeignKey(Kuis, on_delete=models.CASCADE)
    selected_option = models.CharField(max_length=2, verbose_name="Selected Option")
    is_correct = models.BooleanField(verbose_name="Is Correct")

    def __str__(self):
        return f"Answer for {self.kuis.task}: {self.selected_option} ({'Correct' if self.is_correct else 'Incorrect'})"
        
class Quiz(models.Model):
    audio_file = models.URLField()
    correct_answer = models.CharField(max_length=255)
    replays_left = models.IntegerField(default=3)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Quiz {self.id}"
    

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


class User(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


# Create your models here.
from django.db import models

# create(register)
from django.contrib.auth.models import User
# Create your models here.

# Soal


class Passage(models.Model):
    text = models.TextField()


# class Question(models.Model):
#     passage = models.ForeignKey(Passage, on_delete=models.CASCADE)
#     text = models.CharField(max_length=225)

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
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class Instruction(models.Model):
    instruction = models.TextField()

class Image(models.Model):
    image_file = models.ImageField(upload_to='')
    description = models.TextField()

class Audio(models.Model):
    audio_file = models.FileField(upload_to='')

class UserManager(BaseUserManager):
    def create_user(self, email, username, password=None):
        if not email:
            raise ValueError('Users must have an email address')
        if not username:
            raise ValueError('Users must have a username')
        user = self.model(email=self.normalize_email(email), username=username)
        user.set_password(password)
        user.save(using=self._db)
        return user

class User(AbstractBaseUser):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=255, unique=True)
    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
