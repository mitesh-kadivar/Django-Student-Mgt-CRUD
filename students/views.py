
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Student, Department, Course
from .forms import StudentForm


# READ + SEARCH + FILTER + SORT + PAGINATION
def student_list(request):

    students = Student.objects.select_related(
        'department'
    ).prefetch_related('courses')

    # 1. Search
    search = request.GET.get('search', '')

    if search:
        students = students.filter(
            Q(name__icontains=search) |
            Q(enrollment_no__icontains=search) |
            Q(email__icontains=search) |
            Q(mobile__icontains=search)
        )

    # 2. Filter by city
    city = request.GET.get('city', '')

    if city:
        students = students.filter(city__iexact=city)

    # 3. Filter by department
    department = request.GET.get('department', '')

    if department:
        students = students.filter(
            department_id=department
        )

    # 4. Filter by course (ManyToMany)
    course = request.GET.get('course', '')

    if course:
        students = students.filter(
            courses__id=course
        )

    # 5. Filter by programming language
    language = request.GET.get('language', '')

    if language:
        students = students.filter(language=language)

    # 6. Filter by standard/class
    standard = request.GET.get('standard', '')

    if standard:
        students = students.filter(standard=standard)

    # 7. Sorting
    sort = request.GET.get('sort', '-created_at')

    allowed_sort_fields = [
        'name',
        '-name',
        'enrollment_no',
        '-enrollment_no',
        'city',
        '-city',
        'standard',
        '-standard',
        'created_at',
        '-created_at',
    ]

    if sort not in allowed_sort_fields:
        sort = '-created_at'

    students = students.order_by(sort).distinct()

    # 8. Pagination
    paginator = Paginator(students, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'departments': Department.objects.all(),
        'courses': Course.objects.all(),
        'cities': Student.objects.order_by(
            'city'
        ).values_list('city', flat=True).distinct(),
        'search': search,
        'selected_city': city,
        'selected_department': department,
        'selected_course': course,
        'selected_language': language,
        'selected_standard': standard,
        'selected_sort': sort,
    }

    return render(
        request,
        'students/student_list.html',
        context
    )


# CREATE
def student_create(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Add Student'}
    )


# UPDATE
def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Update Student'}
    )


# DELETE
def student_delete(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )
