from django.contrib import admin
from . import models
from . models import Question, Passage, VoiceNote

# Register your models here.

admin.site.register(Question)
admin.site.register(Passage)        
admin.site.register(VoiceNote)