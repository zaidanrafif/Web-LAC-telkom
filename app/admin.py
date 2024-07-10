from django.contrib import admin
from .models import Instruction, Image, Audio, User, Test, Practice, Question, ReadAndSelect, ReadAndComplete, ListenAndType, InteractiveReading, ReadAloud, SpeakAboutThePhoto, ReadThenSpeak, ListenThenSpeak, SpeakingSample
from .models import GapWord, GapOptionWord, GapOptionSentence, HighlightAnswer
from .models import FillInTheBlankQuestion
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

class FillInTheBlankQuestionAdmin(admin.ModelAdmin):
    list_display = ('task', 'sentence', 'hint')
    

    
# class HighlightQuestionInline(admin.TabularInline):
#     model = HighlightQuestion
#     extra = 1

# class InteractiveReadingAdmin(admin.ModelAdmin):
#     inlines = [HighlightQuestionInline]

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
admin.site.register(FillInTheBlankQuestion, FillInTheBlankQuestionAdmin)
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