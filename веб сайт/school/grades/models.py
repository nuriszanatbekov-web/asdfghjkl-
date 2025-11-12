from django.db import models
from students.models import Student

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    lesson_date = models.DateField()
    grade = models.IntegerField()

    def __str__(self):
        return f"{self.student} → {self.grade}"
