from django.contrib import admin
from .models import Kuis, User, Quiz #Answer

# Register your models here.
# admin.site.register(Passage)
# admin.site.register(Question)
# admin.site.register(Option)
# admin.site.register(Answer)

admin.site.register(Kuis)
admin.site.register(Quiz)

class TaskAdmin(admin.ModelAdmin):
    list_display = ('id','title', 'level', 'progress', 'status')
    list_filter = ('level', 'progress')
    search_fields = ('title',)

    # Jika Anda ingin mengurutkan berdasarkan 'status', Anda bisa menambahkan metode berikut:
    def status(self, obj):
        return obj.status
    status.admin_order_field = 'progress'  # Memungkinkan pengurutan berdasarkan 'progress'

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email')
    search_fields = ('username', 'email')