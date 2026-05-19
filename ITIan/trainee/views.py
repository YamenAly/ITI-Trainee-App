from django.shortcuts import render, redirect
from .models import Trainee
from course.models import Course
from .forms import TraineeFormModel
from django.views import View, generic
from django.urls import reverse_lazy


# Create your views here.
# def trainee_list(request):
#     context = {"trainees": Trainee.objects.filter(is_active=True)}
#     return render(request, "trainee/trainee_list.html", context)

class TraineeList(generic.ListView):
    queryset = Trainee.objects.filter(is_active=True)
    template_name = 'trainee/trainee_list.html'
    context_object_name = "trainees"

def trainee_details(request, id):
    context = {"trainee": Trainee.objects.get(pk=id)}
    return render(request, "trainee/trainee_details.html", context)


class TraineeAdd(View):
    def get(self, request):
        context = {"trainees": Trainee.objects.all(), 'form': TraineeFormModel()}
        return render(request, "trainee/trainee_add.html", context)
        
    def post(self, request):
        form = TraineeFormModel(data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return redirect('Trainee_List')
        else:
            context = {
                "trainees": Trainee.objects.all(),
                'form': form,
                'errors': form.errors
            }
            return render(request, 'trainee/trainee_add.html', context)


class TraineeAddGeneric(generic.CreateView):
    model = Trainee
    template_name = 'trainee/trainee_add.html'
    context_object_name = 'trainee'
    form_class = TraineeFormModel
    success_url = reverse_lazy('Trainee_List')

    # form = TraineeForm()
    # if request.method == "POST":
    #     form = TraineeForm(data=request.POST, files=request.FILES)
    #     if form.is_valid():
    #         Trainee.objects.create(
    #             name=form.cleaned_data["name"],
    #             age=form.cleaned_data["age"],
    #             degree=form.cleaned_data["degree"],
    #             image=form.cleaned_data["image"],
    #             course=form.cleaned_data["course"],
    #         )
    #         return redirect("Trainee_List")
    #     else:
    #         print(form.errors)

    # context = {"trainees": Trainee.objects.filter(is_active=True), "form": form}
    # return render(request, "trainee/trainee_add.html", context=context)


def trainee_update(request, id):
    trainee = Trainee.objects.get(pk=id)
    form = TraineeFormModel(instance=trainee)
    
    if request.method == "POST":
        form = TraineeFormModel(data=request.POST, files=request.FILES, instance=trainee)
        if form.is_valid():
            form.save()
            return redirect("Trainee_Details", id=id)

    context = {"form": form, "id": id}
    return render(request, "trainee/trainee_update.html", context)


def trainee_delete(request, id):
    trainee = Trainee.objects.get(pk=id)
    if request.method == "POST":
        trainee.delete()
        return redirect("Trainee_List")

    context = {"trainee": trainee}
    return render(request, "trainee/trainee_delete.html", context)


def trainee_soft_delete(request, id):
    trainee = Trainee.objects.get(pk=id)
    trainee.is_active = False
    trainee.save()
    return redirect("Trainee_List")


from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import TraineeSerializer

class TraineeViewSet(viewsets.ModelViewSet):
    serializer_class = TraineeSerializer

    def get_queryset(self):
        queryset = Trainee.objects.all()
        show_inactive = self.request.query_params.get('show_inactive', 'false').lower() == 'true'
        if not show_inactive:
            queryset = queryset.filter(is_active=True)
        return queryset

    @action(detail=True, methods=['get', 'post'], url_path='soft-delete')
    def soft_delete(self, request, pk=None):
        try:
            trainee = self.get_object()
            trainee.is_active = False
            trainee.save()
            return Response(
                {"detail": f"Trainee '{trainee.name}' has been soft deleted successfully.", "is_active": trainee.is_active},
                status=status.HTTP_200_OK
            )
        except Trainee.DoesNotExist:
            return Response(
                {"detail": "Trainee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

