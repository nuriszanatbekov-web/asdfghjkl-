from django.shortcuts import render, redirect
from .models import Student
from groups.models import Group

def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})

def student_add(request):
    groups = Group.objects.all()
    if request.method == "POST":
        name = request.POST["name"]
        phone = request.POST["phone"]
        group_id = request.POST["group"]
        group = Group.objects.get(id=group_id)
        Student.objects.create(name=name, phone=phone, group=group)
        return redirect("/students/")
    return render(request, "students/student_add.html", {"groups": groups})
