from django.urls import path
from .views import add_student, edit_student, delete_student, students_list

urlpatterns = [
    path('add_student/',add_student, name='add_student'),
    path('edit_student/<int:student_id>/', edit_student, name='edit_student'),
    path('delete_student/<int:student_id>/', delete_student, name='delete_student'),
    path("students_list/", students_list, name="students_list"),
]