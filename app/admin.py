from django.contrib import admin
from . import models
from . models import Question, Passage, VoiceNote, Question2, Option, Title, Duration, UserProfile

# Register your models here.

admin.site.register(Question)
admin.site.register(Passage)        
admin.site.register(VoiceNote)
admin.site.register(Question2)
admin.site.register(Option)
admin.site.register(Title)
admin.site.register(Duration)
admin.site.register(UserProfile)
