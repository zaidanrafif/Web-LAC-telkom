from .models import User
from .models import Question
from django.contrib import admin
from .models import Test, Practice, Question, ReadAndSelect, ReadandComplete, ListenAndType, InteractiveReading, ReadAloud, SpeakAboutThePhoto, ReadThenSpeak, ListenThenSpeak, SpeakingSample
from .models import GapWord, GapOptionWord, GapOptionSentence, HighlightAnswer
from .models import CompleteThePassage

class GapOptionInlineWord(admin.TabularInline):
    model = GapOptionWord
    extra = 1

class GapInline(admin.TabularInline):
    model = GapWord
    extra = 1

class InteractiveReadingAdmin(admin.ModelAdmin):
    inlines = [GapInline]

class GapAdmin(admin.ModelAdmin):
    inlines = [GapOptionInlineWord]
    

class GapOptionInlineSentence(admin.TabularInline):
    model = GapOptionSentence
    extra = 1

class InteractiveReadingAdmin(admin.ModelAdmin):
    inlines = [GapOptionInlineSentence]

# class GapOptionInTitlePassage(admin.TabularInline):
#     model = TitlePassage
#     extra = 1

# class InteractiveReadingAdmin(admin.ModelAdmin):
#     inlines = [GapOptionInTitlePassage]
    
# class GapOptionInIdentifyIdea(admin.TabularInline):
#     model = IdentifyIdea
#     extra = 1

# class InteractiveReadingAdmin(admin.ModelAdmin):
#     inlines = [GapOptionInIdentifyIdea]
    
class HighlightAnswerInline(admin.TabularInline):
    model = HighlightAnswer
    extra = 1

class HighlightInteractiveReadingAdmin(admin.ModelAdmin):
    inlines = [HighlightAnswerInline]

    

    
# class HighlightQuestionInline(admin.TabularInline):
#     model = HighlightQuestion
#     extra = 1

# class InteractiveReadingAdmin(admin.ModelAdmin):
#     inlines = [HighlightQuestionInline]

from django.contrib import admin
from .models import ListenAndRespond, ResponseOption

class ResponseOptionInline(admin.TabularInline):
    model = ResponseOption
    extra = 5

class ListenAndRespondAdmin(admin.ModelAdmin):
    inlines = [ResponseOptionInline]

admin.site.register(ListenAndRespond, ListenAndRespondAdmin)

# from .models import QuestionAudio

# @admin.register(QuestionAudio)
# class QuestionAdmin(admin.ModelAdmin):
#     list_display = ['audio', 'response_text']
#     search_fields = ['response_text']

from . import models
from . models import Question
from .models import User, Quiz  # Answer
from .models import FillTheBlanks
from .models import InteractiveWriting
# Register your models here.

admin.site.register(Question)
admin.site.register(InteractiveWriting)
# admin.site.register(Passage)
# admin.site.register(VoiceNote)
# admin.site.register(Question2)
# admin.site.register(Option)
# admin.site.register(Title)
# admin.site.register(Duration)
# admin.site.register(UserProfile)
admin.site.register(FillTheBlanks)
admin.site.register(ReadandComplete)

# Register your models here.
# admin.site.register(Passage)
# admin.site.register(Question)
# admin.site.register(Option)
# admin.site.register(Answer)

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

from .models import User, Test, Practice, Question, ReadAndSelect, ReadandComplete, FillTheBlanks, ListenAndType, InteractiveReading, ReadAloud, SpeakAboutThePhoto, ReadThenSpeak, ListenThenSpeak, SpeakingSample, WriteAboutThePhoto, WritingSample

# Register your models here.
admin.site.register(User)
admin.site.register(Test)
admin.site.register(Practice)
# admin.site.register(Question)
admin.site.register(ReadAndSelect)
admin.site.register(ListenAndType)
admin.site.register(InteractiveReading)
admin.site.register(GapWord, GapAdmin)
admin.site.register(GapOptionWord)
admin.site.register(GapOptionSentence)
# admin.site.register(TitlePassage)
# admin.site.register(IdentifyIdea)
admin.site.register(HighlightAnswer)
admin.site.register(CompleteThePassage)
# admin.site.register(HighlightQuestion)
admin.site.register(ReadAloud)
admin.site.register(ReadThenSpeak)
admin.site.register(ListenThenSpeak)
admin.site.register(SpeakingSample)
admin.site.register(SpeakAboutThePhoto)
from.models import Question
from.models import User



# @admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email')
    search_fields = ('username', 'email')
admin.site.register(WriteAboutThePhoto)
admin.site.register(WritingSample)
