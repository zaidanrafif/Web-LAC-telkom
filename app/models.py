from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models
from django import forms
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError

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

# class Kuis(models.Model):
#     task = models.IntegerField(
#         verbose_name="Task", help_text="The level of the task")
#     text_before_blank = models.TextField(
#         verbose_name="Text Before Blank", help_text="Text before the blank")
#     text_after_blank = models.TextField(
#         verbose_name="Text After Blank", help_text="Text after the blank")
#     question = models.TextField(
#         verbose_name="Pertanyaan", help_text="Pertanyaan")
#     a1 = models.TextField(verbose_name="A1", help_text="Jawaban 1")
#     a2 = models.TextField(verbose_name="A2", help_text="Jawaban 2")
#     a3 = models.TextField(verbose_name="A3", help_text="Jawaban 3")
#     a4 = models.TextField(verbose_name="A4", help_text="Jawaban 4")
#     correct_option = models.TextField(
#         verbose_name="Correct Option", help_text="Jawaban yang benar")
#     progress = models.IntegerField(
#         default=0,
#         verbose_name="Progress",
#         help_text="The progress of the task in percentage (0-100).",
#         validators=[
#             MinValueValidator(0),
#             MaxValueValidator(100)
#         ]
#     )

#     def __str__(self):
#         return f"Kuis {self.task}"


# class Answer(models.Model):
#     kuis = models.ForeignKey(Kuis, on_delete=models.CASCADE)
#     selected_option = models.CharField(
#         max_length=2, verbose_name="Selected Option")
#     is_correct = models.BooleanField(verbose_name="Is Correct")

#     def __str__(self):
#         return f"Answer for {self.kuis.task}: {self.selected_option} ({'Correct' if self.is_correct else 'Incorrect'})"


# class Quiz(models.Model):
#     audio_file = models.URLField()
#     correct_answer = models.CharField(max_length=255)
#     replays_left = models.IntegerField(default=3)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Quiz {self.id}"


class Practice(models.Model):
    practice_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tanggal = models.DateField()
    durasi = models.DurationField()

    def _str_(self):
        return f'Practice {self.practice_id}'
    
class Test(models.Model):
    test_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tanggal = models.DateField()
    durasi = models.DurationField()

    def _str_(self):
        return f'Test {self.test_id}'
    
class Question(models.Model):
    question_id = models.AutoField(primary_key=True)
    test = models.ForeignKey(Test, on_delete=models.CASCADE, null=True, blank=True)
    text = models.CharField(max_length=255)
    practice = models.ForeignKey(Practice, on_delete=models.CASCADE, null=True, blank=True)
    def clean(self):
        if self.test and self.practice:
            raise ValidationError('Hanya boleh ada satu foreign key yang diisi, antara test atau practice.')
        elif not self.test and not self.practice:
            raise ValidationError('Salah satu dari foreign key test atau practice harus diisi.')

    def __str__(self):
        return f'Question {self.question_id}'


# class Answer(models.Model):
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     text = models.CharField(max_length=3, choices=[
#                             ('yes', 'Yes'), ('no', 'No')])
#     is_correct = models.BooleanField()

#     def __str__(self):
#         return f"{self.text} - {self.is_correct}"


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def _str_(self):
        return f'User {self.user_id}'
    
# Create your models here.

# create(register)
# Create your models here.

# Soal


# class Passage(models.Model):
#     text = models.TextField()


# class Question(models.Model):
#     passage = models.ForeignKey(Passage, on_delete=models.CASCADE)
#     text = models.CharField(max_length=225)

# class VoiceNote(models.Model):
#     title = models.CharField(max_length=100)
#     audio_file = models.FileField(upload_to='voice_notes/')

#     def __str__(self):
#         return self.title


# class Question2(models.Model):
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     text = models.CharField(max_length=225)


# class Option(models.Model):
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     text = models.CharField(max_length=250)
#     is_correct = models.BooleanField(default=False)

# Test


# class Title(models.Model):
#     text = models.CharField(max_length=225)


# class Duration(models.Model):
#     title = models.ForeignKey(Title, on_delete=models.CASCADE)
#     duration = models.IntegerField()

# Register


# class UserProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)


# class Instruction(models.Model):
#     instruction = models.TextField()


# class Image(models.Model):
#     image_file = models.ImageField(upload_to='image/')
#     description = models.TextField()


# class Audio(models.Model):
#     audio_file = models.FileField(upload_to='')


class ReadAndSelect(models.Model):
    read_and_select_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    word = models.CharField(max_length=50)
    true = models.BooleanField(default=True)

    def _str_(self):
        return f'ReadAndSelect {self.read_and_select_id}'


# class FillInTheBlanks(models.Model):
#     fill_in_the_blanks_id = models.AutoField(primary_key=True)
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     paragraf = models.TextField()
#     status = models.CharField(max_length=50)

#     def _str_(self):
#         return f'FillInTheBlanks {self.fill_in_the_blanks_id}'


class ListenAndType(models.Model):
    listen_and_type_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    audiofile = models.FileField(upload_to='audio/')

    def str(self):
        return f'ListenAndType {self.listen_and_type_id}'

class InteractiveReading(models.Model):
    interactive_reading_id = models.IntegerField(verbose_name="ID", help_text="The ID of interactive reading")
    paragraf = models.TextField(verbose_name="Paragraf", help_text="Paragraf yang mengandung gap")
    soal = models.CharField(max_length=100, verbose_name="Soal", help_text="Pertanyaan terkait paragraf")
    # question_type = models.CharField(max_length=50, verbose_name="Question Type", help_text="Tipe soal")
    # gap_number = models.IntegerField(verbose_name="Gap Number", help_text="Jumlah gap dalam paragraf")

    def __str__(self):
        return f"InteractiveReading {self.interactive_reading_id}"
    

class GapWord(models.Model):
    interactive_reading = models.ForeignKey(InteractiveReading, related_name='gaps', on_delete=models.CASCADE)
    gap_number = models.IntegerField(verbose_name="Gap Number", help_text="Nomor gap dalam paragraf")

    def __str__(self):
        return f"Gap {self.gap_number} in InteractiveReading {self.interactive_reading.interactive_reading_id}"

class GapOptionWord(models.Model):
    gap = models.ForeignKey(GapWord, related_name='options', on_delete=models.CASCADE)
    option_text = models.CharField(max_length=255, verbose_name="Option Text", help_text="Teks opsi jawaban")
    is_correct = models.BooleanField(default=False, verbose_name="Is Correct", help_text="Apakah opsi ini benar")

    def __str__(self):
        return f"Option for Gap {self.gap.gap_number} in InteractiveReading {self.gap.interactive_reading.interactive_reading_id}"

# class Answer(models.Model):
#     gap = models.ForeignKey(GapWord, on_delete=models.CASCADE)
#     selected_option = models.CharField(max_length=255, verbose_name="Selected Option", help_text="Opsi yang dipilih")
#     is_correct = models.BooleanField(verbose_name="Is Correct", help_text="Apakah jawaban benar")

#     def __str__(self):
#         return f"Answer for Gap {self.gap.gap_number} in InteractiveReading {self.gap.interactive_reading.task}: {self.selected_option} ({'Correct' if self.is_correct else 'Incorrect'})"
    
class GapOptionSentence(models.Model):
    interactive_reading = models.ForeignKey(InteractiveReading, related_name='sentence_options', on_delete=models.CASCADE)
    option_text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f'Option for InteractiveReading {self.interactive_reading_id}'
    
class CompleteThePassage(models.Model):
    interactive_reading = models.ForeignKey(InteractiveReading, related_name='complete_passages', on_delete=models.CASCADE)
    text_before_blank = models.TextField(verbose_name="Text Before Blank", help_text="Text before the blank")
    text_after_blank = models.TextField(verbose_name="Text After Blank", help_text="Text after the blank")
    a1 = models.TextField(verbose_name="A1", help_text="Jawaban 1")
    a2 = models.TextField(verbose_name="A2", help_text="Jawaban 2")
    a3 = models.TextField(verbose_name="A3", help_text="Jawaban 3")
    a4 = models.TextField(verbose_name="A4", help_text="Jawaban 4")
    correct_option = models.TextField(verbose_name="Correct Option", help_text="Jawaban yang benar")

    def __str__(self):
        return f"CompleteThePassage {self.interactive_reading.interactive_reading_id}"
    
    
class HighlightAnswer(models.Model):
    highlight_reading = models.ForeignKey(InteractiveReading, related_name='answers', on_delete=models.CASCADE)
    highlighted_text = models.TextField(verbose_name="Highlighted Text")
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f'Answer for HighlightInteractiveReading {self.highlight_reading_id}'

class ReadAloud(models.Model):
    read_aloud_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    statement = models.TextField()

    def str(self):
        return f'ReadAloud {self.read_aloud_id}'

class SpeakAboutThePhoto(models.Model):
    speak_about_the_photo_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    image_file = models.ImageField(upload_to='image/')

    def str(self):
        return f'SpeakAboutThePhoto {self.speak_about_the_photo_id}'

class ReadThenSpeak(models.Model):
    read_then_speak_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()
    question_list = models.JSONField()

    def str(self):
        return f'ReadThenSpeak {self.read_then_speak_id}'

class ListenThenSpeak(models.Model):
    listen_then_speak_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    audiofile = models.FileField(upload_to='audio/')
    
    def str(self):
        return f'ListenThenSpeak {self.listen_then_speak_id}'

class SpeakingSample(models.Model):
    speaking_sample_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()

    def str(self):
        return f'SpeakingSample {self.speaking_sample_id}'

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


# class User(AbstractBaseUser):
#     email = models.EmailField(unique=True)
#     username = models.CharField(max_length=255, unique=True)
#     objects = UserManager()
#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = ['username']


class FillTheBlanks(models.Model):
    fill_in_the_blanks_id = models.AutoField(primary_key=True)
    # fillid = models.IntegerField(verbose_name="fill the blanks ID", help_text="The ID of this question")
    soal_p1 = models.CharField(max_length=255)
    soal_p2 = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.soal_p1} / {self.soal_p2}"


class ReadandComplete(models.Model):
    read_and_complete_id = models.AutoField(primary_key=True)
    # readid = models.IntegerField(verbose_name="read and complete ID", help_text="The ID of this question")
    soal_p1 = models.CharField(max_length=255)
    soal_p2 = models.CharField(max_length=255)
    soal_p3 = models.CharField(max_length=255)
    soal_p4 = models.CharField(max_length=255)
    soal_p5 = models.CharField(max_length=255)
    soal_p6 = models.CharField(max_length=255)
    soal_p7 = models.CharField(max_length=255)
    soal_p8 = models.CharField(max_length=255)
    soal_p9 = models.CharField(max_length=255)
    soal_p10 = models.CharField(max_length=255)
    soal_p11 = models.CharField(max_length=255)
    soal_p12 = models.CharField(max_length=255)
    soal_p13 = models.CharField(max_length=255)
    soal_p14 = models.CharField(max_length=255)
    soal_p15 = models.CharField(max_length=255)
    soal_p16 = models.CharField(max_length=255)
    soal_p17 = models.CharField(max_length=255)
    soal_p18 = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.soal_p1} / {self.soal_p2} / {self.soal_p3} / {self.soal_p4} / {self.soal_p5} / {self.soal_p6} / {self.soal_p7} / {self.soal_p8} / {self.soal_p9} / {self.soal_p10} / {self.soal_p11} / {self.soal_p12} / {self.soal_p13} / {self.soal_p14} / {self.soal_p15} / {self.soal_p16} / {self.soal_p17} / {self.soal_p18}"
    def _str_(self):
        return f'SpeakingSample {self.speaking_sample_id}'

class InteractiveWriting(models.Model):
    interactive_writing_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic1 = models.TextField()
    topic2 = models.TextField()

    def _str_(self):
        return f'InteractiveWriting {self.interactive_writing_id}'
    
class WriteAboutThePhoto(models.Model):
    write_about_the_photo_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    image_file = models.ImageField(upload_to='image/')

    def _str_(self):
        return f'WriteAboutThePhoto {self.write_about_the_photo_id}'

class SummarizeTheConversation(models.Model):
    summarize_the_conversation_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    def _str_(self):
        return f'SummarizeTheConversation {self.summarize_the_conversation_id}'
    
class WritingSample(models.Model):
    write_sample_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()

    def _str_(self):
        return f'WritingSample {self.write_sample_id}'


class ListenAndRespond(models.Model):
    listenid = models.IntegerField(verbose_name="listen and respond ID", help_text="The ID of this question")
    audio = models.FileField(upload_to='audios/')
    question = models.CharField(max_length=255)
    response_text = models.CharField(max_length=255, default="Hi! How can I help you?")

    def __str__(self):
        return self.question

class ResponseOption(models.Model):
    listen_and_respond = models.ForeignKey(ListenAndRespond, related_name='options', on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text
    
# class QuestionAudio(models.Model):
#     audio = models.FileField(upload_to='audios/')
#     response_text = models.CharField(max_length=255, blank=True, null=True)

#     def __str__(self):
#         return f"Question {self.id}"

# from django.db import models

# class ListenAndRespond(models.Model):
#     audio = models.FileField(upload_to='audio/')
#     question = models.CharField(max_length=255)
#     option1 = models.CharField(max_length=255)
#     option2 = models.CharField(max_length=255)
#     option3 = models.CharField(max_length=255)
#     option4 = models.CharField(max_length=255)
#     option5 = models.CharField(max_length=255)
#     correct_answer = models.IntegerField(choices=[
#         (1, 'Option 1'),
#         (2, 'Option 2'),
#         (3, 'Option 3'),
#         (4, 'Option 4'),
#         (5, 'Option 5')
#     ])

#     def __str__(self):
#         return self.question