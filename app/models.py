from django.db import models
from django import forms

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

    def _str_(self):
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

# class FillInTheBlanks(models.Model):
#     fill_in_the_blanks_id = models.AutoField(primary_key=True)
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     paragraf = models.TextField()
#     status = models.CharField(max_length=50)

#     def _str_(self):
#         return f'FillInTheBlanks {self.fill_in_the_blanks_id}'

class FillInTheBlankQuestion(models.Model):
    task = models.IntegerField(verbose_name="Task", help_text="The level of the task")
    sentence = models.TextField(verbose_name="Sentence", help_text="The sentence with a missing word")
    correct_word = models.CharField(max_length=50, verbose_name="Correct Word", help_text="The correct word to fill the blank")
    hint = models.CharField(max_length=1, verbose_name="Hint", help_text="First letter of the correct word")

    def __str__(self):
        return f"Task {self.task}: {self.sentence[:50]}..."

class ListenAndType(models.Model):
    listen_and_type_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    audiofile = models.FileField(upload_to='audio/')
    jawaban = models.TextField()

    def _str_(self):
        return f'ListenAndType {self.listen_and_type_id}'

class InteractiveReading(models.Model):
    task = models.IntegerField(verbose_name="Task", help_text="The level of the task")
    paragraf = models.TextField(verbose_name="Paragraf", help_text="Paragraf yang mengandung gap")
    soal = models.CharField(max_length=100, verbose_name="Soal", help_text="Pertanyaan terkait paragraf")
    question_type = models.CharField(max_length=50, verbose_name="Question Type", help_text="Tipe soal")
    gap_number = models.IntegerField(verbose_name="Gap Number", help_text="Jumlah gap dalam paragraf")

    def __str__(self):
        return f"InteractiveReading {self.task}"
    

class GapWord(models.Model):
    interactive_reading = models.ForeignKey(InteractiveReading, related_name='gaps', on_delete=models.CASCADE)
    gap_number = models.IntegerField(verbose_name="Gap Number", help_text="Nomor gap dalam paragraf")

    def __str__(self):
        return f"Gap {self.gap_number} in InteractiveReading {self.interactive_reading.task}"

class GapOptionWord(models.Model):
    gap = models.ForeignKey(GapWord, related_name='options', on_delete=models.CASCADE)
    option_text = models.CharField(max_length=255, verbose_name="Option Text", help_text="Teks opsi jawaban")
    is_correct = models.BooleanField(default=False, verbose_name="Is Correct", help_text="Apakah opsi ini benar")

    def __str__(self):
        return f"Option for Gap {self.gap.gap_number} in InteractiveReading {self.gap.interactive_reading.task}"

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
    # question = models.TextField(verbose_name="Pertanyaan", help_text="Pertanyaan")
    a1 = models.TextField(verbose_name="A1", help_text="Jawaban 1")
    a2 = models.TextField(verbose_name="A2", help_text="Jawaban 2")
    a3 = models.TextField(verbose_name="A3", help_text="Jawaban 3")
    a4 = models.TextField(verbose_name="A4", help_text="Jawaban 4")
    correct_option = models.TextField(verbose_name="Correct Option", help_text="Jawaban yang benar")

    def __str__(self):
        return f"CompleteThePassage {self.interactive_reading.task}"
    
# class TitlePassage(models.Model):
#     interactive_reading = models.ForeignKey(InteractiveReading, related_name='title_options', on_delete=models.CASCADE)
#     option_title = models.CharField(max_length=255)
#     is_correct = models.BooleanField(default=False)

#     def __str__(self):
#         return f'Option for InteractiveReading {self.interactive_reading_id}'
    
# class IdentifyIdea(models.Model):
#     interactive_reading = models.ForeignKey(InteractiveReading, related_name='idea_options', on_delete=models.CASCADE)
#     option_title = models.CharField(max_length=255)
#     is_correct = models.BooleanField(default=False)

#     def __str__(self):
#         return f'Option for InteractiveReading {self.interactive_reading_id}'
    
class HighlightAnswer(models.Model):
    highlight_reading = models.ForeignKey(InteractiveReading, related_name='answers', on_delete=models.CASCADE)
    highlighted_text = models.TextField(verbose_name="Highlighted Text")
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f'Answer for HighlightInteractiveReading {self.highlight_reading_id}'
    
# class HighlightQuestion(models.Model):
#     interactive_reading = models.ForeignKey(InteractiveReading, related_name='highlight_questions', on_delete=models.CASCADE)
#     question_text = models.CharField(max_length=255)
#     correct_answer_start = models.IntegerField()  # start index of the correct answer in the paragraph
#     correct_answer_end = models.IntegerField()    # end index of the correct answer in the paragraph

#     def __str__(self):
#         return f'HighlightQuestion {self.id} for InteractiveReading {self.interactive_reading_id}'

class ReadAloud(models.Model):
    read_aloud_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    pertanyaan = models.TextField()
    kuncijawaban = models.FileField(upload_to='audio/')
    jawaban = models.FileField(upload_to='audio/')
    

    def _str_(self):
        return f'ReadAloud {self.read_aloud_id}'

class SpeakAboutThePhoto(models.Model):
    speak_about_the_photo_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    image_file = models.ImageField(upload_to='image/')
    sample = models.FileField(upload_to='sampleaudio/')

    def str(self):
        return f'SpeakAboutThePhoto {self.speak_about_the_photo_id}'

class ReadThenSpeak(models.Model):
    read_then_speak_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()
    sample = models.FileField(upload_to='sampleaudio/')

    def str(self):
        return f'ReadThenSpeak {self.read_then_speak_id}'

class ListenThenSpeak(models.Model):
    listen_then_speak_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    audiofile = models.FileField(upload_to='audio/')
    sample = models.FileField(upload_to='sampleaudio/')
    
    def str(self):
        return f'ListenThenSpeak {self.listen_then_speak_id}'

class SpeakingSample(models.Model):
    speaking_sample_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    topic = models.TextField()
    sample = models.FileField(upload_to='sampleaudio/')

    def str(self):
        return f'SpeakingSample {self.speaking_sample_id}'