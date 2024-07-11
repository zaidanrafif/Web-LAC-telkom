from django.db import models
from django.core.exceptions import ValidationError

class Instruction(models.Model):
    instruction = models.TextField()

class Image(models.Model):
    image_file = models.ImageField(upload_to='image/')
    description = models.TextField()

class Audio(models.Model):
    audio_file = models.FileField(upload_to='')

class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def _str_(self):
        return f'User {self.user_id}'

class Test(models.Model):
    test_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tanggal = models.DateField()
    durasi = models.DurationField()

    def _str_(self):
        return f'Test {self.test_id}'

class Practice(models.Model):
    practice_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tanggal = models.DateField()
    durasi = models.DurationField()

    def _str_(self):
        return f'Practice {self.practice_id}'

class Question(models.Model):
    question_id = models.AutoField(primary_key=True)
    test = models.ForeignKey(Test, on_delete=models.CASCADE, null=True, blank=True)
    practice = models.ForeignKey(Practice, on_delete=models.CASCADE, null=True, blank=True)
    def clean(self):
        if self.test and self.practice:
            raise ValidationError('Hanya boleh ada satu foreign key yang diisi, antara test atau practice.')
        elif not self.test and not self.practice:
            raise ValidationError('Salah satu dari foreign key test atau practice harus diisi.')

    def __str__(self):
        return f'Question {self.question_id}'

class ReadAndSelect(models.Model):
    read_and_select_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    word = models.CharField(max_length=50)
    true = models.BooleanField(default=True)

    def _str_(self):
        return f'ReadAndSelect {self.read_and_select_id}'

class ReadAndComplete(models.Model):
    read_and_complete_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    pertanyaan = models.TextField()
    status = models.CharField(max_length=50)

    def _str_(self):
        return f'ReadAndComplete {self.read_and_complete_id}'

class FillInTheBlanks(models.Model):
    fill_in_the_blanks_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    paragraf = models.TextField()
    status = models.CharField(max_length=50)

    def _str_(self):
        return f'FillInTheBlanks {self.fill_in_the_blanks_id}'

class ListenAndType(models.Model):
    listen_and_type_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    audiofile = models.FileField(upload_to='audio/')
    answer = models.TextField()

    def _str_(self):
        return f'ListenAndType {self.listen_and_type_id}'

class InteractiveReading(models.Model):
    interactive_reading_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    paragraf = models.TextField()
    jawaban = models.TextField()

    def _str_(self):
        return f'InteractiveReading {self.interactive_reading_id}'

class ReadAloud(models.Model):
    read_aloud_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    statement = models.TextField()
    sample = models.FileField(upload_to='sampleaudio/')

    def _str_(self):
        return f'ReadAloud {self.read_aloud_id}'

class SpeakAboutThePhoto(models.Model):
    speak_about_the_photo_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    image_file = models.ImageField(upload_to='image/')
    sample = models.FileField(upload_to='sampleaudio/')

    def _str_(self):
        return f'SpeakAboutThePhoto {self.speak_about_the_photo_id}'

class ReadThenSpeak(models.Model):
    read_then_speak_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()
    question_list = models.JSONField()
    sample = models.FileField(upload_to='sampleaudio/')

    def _str_(self):
        return f'ReadThenSpeak {self.read_then_speak_id}'

class ListenThenSpeak(models.Model):
    listen_then_speak_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    audiofile = models.FileField(upload_to='audio/')
    sample = models.FileField(upload_to='sampleaudio/')
    
    def _str_(self):
        return f'ListenThenSpeak {self.listen_then_speak_id}'

class SpeakingSample(models.Model):
    speaking_sample_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()
    sample = models.FileField(upload_to='sampleaudio/')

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