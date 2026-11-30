
from django.contrib import admin
from .models import Student, Department, Course

# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'enrollment_no',
        'name',
        'email',
        'mobile',
        'city',
        'department'
    )
    search_fields = ('name', 'enrollment_no', 'email')
    list_filter = ('city', 'department', 'language')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')