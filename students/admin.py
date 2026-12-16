from django.contrib import admin
from .models import Students

class StudentsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'age', 'course')

    search_fields = ('name', 'email', 'course')

    list_filter = ('course', 'age')

admin.site.register(Students, StudentsAdmin)