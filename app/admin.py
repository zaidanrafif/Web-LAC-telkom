from django.contrib import admin
from .models import Instruction, Image, Audio, User, Test, Practice, Question, ReadAndSelect, ReadAndComplete, FillInTheBlanks, ListenAndType, InteractiveReading, ReadAloud, SpeakAboutThePhoto, ReadThenSpeak, ListenThenSpeak, SpeakingSample, WriteAboutThePhoto, WritingSample

# Register your models here.
admin.site.register(Instruction)
admin.site.register(Image)
admin.site.register(Audio)
admin.site.register(User)
admin.site.register(Test)
admin.site.register(Practice)
admin.site.register(Question)
admin.site.register(ReadAndSelect)
admin.site.register(ReadAndComplete)
admin.site.register(FillInTheBlanks)
admin.site.register(ListenAndType)
admin.site.register(InteractiveReading)
admin.site.register(ReadAloud)
admin.site.register(ReadThenSpeak)
admin.site.register(ListenThenSpeak)
admin.site.register(SpeakingSample)
admin.site.register(SpeakAboutThePhoto)
admin.site.register(WriteAboutThePhoto)
admin.site.register(WritingSample)