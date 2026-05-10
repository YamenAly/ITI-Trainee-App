from django.shortcuts import render, redirect
from course.models import Course

from .forms import TraineeForm, TraineeFormModel
from .models import Trainee


# Create your views here.
def trainee_list(request):
    context = {"trainees": Trainee.objects.all()}
    return render(request, "trainee/trainee_list.html", context)


def trainee_details(request, id):
    context = {"trainee": Trainee.objects.get(pk=id)}
    return render(request, "trainee/trainee_details.html", context)


def trainee_add(request):
    if request.method == "POST":
        Trainee.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            degree=request.POST.get("degree"),
        )
        return redirect("Trainee_List")

    return render(request, "trainee/trainee_add.html")


def trainee_AddForm(request):
    context = {"trainees": Trainee.objects.all(), "form": TraineeForm()}

    if request.method == "POST":
        form = TraineeForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            print("\nTHIS IS VALID\n")
            Trainee.objects.create(
                name=request.POST["name"],
                age=request.POST["age"],
                degree=request.POST["degree"],
                image=request.FILES["image"],
                course=Course.objects.get(pk=request.POST["course"]),
            )
            return redirect("Trainee_List")
        else:
            print(form.errors)

    return render(request, "trainee/trainee_add.html", context=context)


def trainee_update(request, id):
    if request.method == "POST":
        trainee = Trainee.objects.get(ID=id)
        trainee.name = request.POST.get("name")
        trainee.age = request.POST.get("age")
        trainee.degree = request.POST.get("degree")
        trainee.save()
        return redirect("Trainee_Details", id=id)

    context = {"trainees": Trainee.objects.all(), "id": id}
    return render(request, "trainee/trainee_update.html", context)


def trainee_delete(request, id):
    if request.method == "POST":
        Trainee.objects.get(ID=id).delete()
        return redirect("Trainee_List")

    context = {"trainees": Trainee.objects.all(), "id": id}
    return render(request, "trainee/trainee_delete.html", context)

