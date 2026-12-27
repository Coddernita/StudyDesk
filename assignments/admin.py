from django.contrib import admin
from .models import Assignment


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'course_code',
        'due_date',
        'priority',
        'status',
        'user',
    )

    list_filter = ('priority', 'status', 'due_date')
    search_fields = ('title', 'course_code')
    ordering = ('due_date',)