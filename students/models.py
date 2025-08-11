from django.db import models
from users.models import User

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()


class AuditLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, null=True, blank=True)
    deleted_id = models.IntegerField(null=True, blank=True)
    old_value = models.IntegerField(null=True, blank=True)
    new_value = models.IntegerField(null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    action = models.CharField(max_length=100)
