from django.shortcuts import render, redirect
from .models import Courses
from .forms import CourseForm
from django.contrib.auth.decorators import login_required

def course_catalog(request):
    courses = Courses.objects.all()
    return render(request, "courses/catalogger.html", {"courses": courses})

#@login_required
def course_add(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("course_catalog")
    else:
        form = CourseForm()

    return render(request, "courses/course_form.html", {"form": form})

@login_required
def course_delete(request, id):
    course = Courses.objects.get(id=id)
    course.delete()
    return redirect("course_catalog")

@login_required
def course_update(request, id):
    course = Courses.objects.get(id=id)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect("course_catalog")
    else:
        form = CourseForm(instance=course)
    return render(request, "courses/update_form.html", {"form": form})
