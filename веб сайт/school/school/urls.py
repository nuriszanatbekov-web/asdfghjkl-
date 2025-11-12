from django.contrib import admin
from django.urls import path
from students.views import student_list, student_add

urlpatterns = [
    path('admin/', admin.site.urls),

    path('students/', student_list),
    path('students/add/', student_add),
]
