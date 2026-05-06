from django.shortcuts import render, redirect
from .models import Course
from django.utils import timezone

# Create your views here.
def course_list(request):
    context = {"courses": Course.objects.all()}
    return render(request, "course/course_list.html", context)
def course_details(request,id):
    context = {"course": Course.objects.get(ID=id)}
    return render(request, "course/course_details.html", context)
def course_add(request):
    if(request.method == "POST"):
        Course.objects.create(
            name = request.POST.get("name"),
            code = request.POST.get("code"),
            track = request.POST.get("track"),
            created_at = timezone.now(),
            updated_at = timezone.now()
        )
        return redirect("Course_List")
    return render(request, "course/course_add.html")

def course_update(request, id):
    if(request.method == "POST"):
        course = Course.objects.get(ID=id)
        course.name = request.POST.get("name")
        course.code = request.POST.get("code")
        course.track = request.POST.get("track")
        course.save()
        return redirect("Course_Details", id=id)
    context = {"courses": Course.objects.all(), "id": id}
    return render(request, "course/course_update.html", context)

def course_delete(request, id):
    if(request.method == "POST"):
        Course.objects.get(ID=id).delete()
        return redirect("Course_List")
    context = {"courses": Course.objects.all(), "id": id}
    return render(request, "course/course_delete.html", context)