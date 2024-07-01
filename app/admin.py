from django.contrib import admin
from .models import Instruction, Image, Audio

# Register your models here.
admin.site.register(Instruction)
admin.site.register(Image)
admin.site.register(Audio)