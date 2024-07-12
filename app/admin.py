from .models import User
from .models import Question, Answer
from django.contrib import admin
from . import models
from . models import Question, Passage, VoiceNote, Question2, Option, Title, Duration, UserProfile, Soal, Soalisikata
from .models import Kuis, User, Quiz  # Answer
from .models import Instruction, Image, Audio
# Register your models here.

admin.site.register(Question)
admin.site.register(Passage)
admin.site.register(VoiceNote)
admin.site.register(Question2)
admin.site.register(Option)
admin.site.register(Title)
admin.site.register(Duration)
admin.site.register(UserProfile)
admin.site.register(Soal)
admin.site.register(Soalisikata)

# Register your models here.
# admin.site.register(Passage)
# admin.site.register(Question)
# admin.site.register(Option)
# admin.site.register(Answer)

admin.site.register(Kuis)
admin.site.register(Quiz)


class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'level', 'progress', 'status')
    list_filter = ('level', 'progress')
    search_fields = ('title',)

    # Jika Anda ingin mengurutkan berdasarkan 'status', Anda bisa menambahkan metode berikut:
    def status(self, obj):
        return obj.status
    # Memungkinkan pengurutan berdasarkan 'progress'
    status.admin_order_field = 'progress'

# @admin.register(User)


class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email')
    search_fields = ('username', 'email')


# Register your models here.
admin.site.register(Instruction)
admin.site.register(Image)
admin.site.register(Audio)


admin.site.register(Answer)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email')
    search_fields = ('username', 'email')
