from django.contrib import admin

# Register your models here.
from . import models
from .models import Passage, Question, Option, Title, Duration, UserProfile

admin.site.register(Passage)
admin.site.register(Question)
admin.site.register(Option)
admin.site.register(Title)
admin.site.register(Duration)
admin.site.register(UserProfile)
