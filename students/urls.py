from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.student_list,
        name='student_list'
    ),

    path(
        'student/add/',
        views.student_create,
        name='student_create'
    ),

    path(
        'student/edit/<int:pk>/',
        views.student_update,
        name='student_update'
    ),

    path(
        'student/delete/<int:pk>/',
        views.student_delete,
        name='student_delete'
    ),
]