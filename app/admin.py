from django.contrib import admin

# Register your models here.
from . import models
from .models import Passage, Question2, Question

admin.site.register(Passage)
admin.site.register(Question2)
admin.site.register(Question)

