from .models import Student, AuditLog
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from .forms import StudentForm
from users.auth import login_required

@login_required
@csrf_protect
def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            subject = form.cleaned_data['subject']
            if Student.objects.filter(name=name, subject=subject).exists():
                messages.error(request, "Student with this name and subject already exists.")
            else:
                student = form.save()
                marks = form.cleaned_data['marks']
                AuditLog.objects.create(
                user=request.user,
                student=student,
                action="add",
                old_value=None,
                new_value=marks)
                messages.success(request, "Student added successfully.")
            return redirect('students_list')
        else:
            messages.error(request, "Please fill the form correctly.")
            return redirect('students_list')
    else:
        return redirect('students_list')


@login_required
@csrf_protect
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            old_marks = student.marks
            student = form.save()
            new_marks = student.marks
            AuditLog.objects.create(
                user=request.user,
                student=student,
                action="edit",
                old_value=old_marks,
                new_value=new_marks)
            messages.success(request, "Student updated successfully.")
            return redirect('students_list')

@login_required
@csrf_protect
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        deleted_student_id = student.id
        student.delete()
        AuditLog.objects.create(
            user=request.user,
            student=None,
            deleted_id=deleted_student_id,
            action="delete",
            old_value=None,
            new_value=None)
        messages.success(request, "Student deleted successfully.")
        return redirect('students_list')

@login_required
def students_list(request):
    students = Student.objects.all()
    return render(request, "students_list.html", {"students": students, "form":StudentForm()})
