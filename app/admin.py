from django.contrib import admin

from.models import Question, Answer
from.models import QuestionEssay, AnswerEssay
from.models import User


admin.site.register(Answer)
admin.site.register(Question)

from django.contrib import admin

@admin.register(QuestionEssay)
class QuestionEssayAdmin(admin.ModelAdmin):
    list_display = ('id', 'text')
    search_fields = ('text',)

@admin.register(AnswerEssay)
class AnswerEssayAdmin(admin.ModelAdmin):
    list_display = ('id', 'question', 'text', 'created_at')
    search_fields = ('text',)
    list_filter = ('created_at', 'question')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email')
    search_fields = ('username', 'email')