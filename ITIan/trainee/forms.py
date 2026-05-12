from django import forms
from .models import Trainee
from course.models import Course

# Create your forms here.
class TraineeForm(forms.Form):
    name=forms.CharField(max_length=100, required=True)
    age=forms.IntegerField(required=True)
    degree=forms.DecimalField(decimal_places=2, max_digits=4 ,required=True)
    image=forms.ImageField(label="Profile image")
    course=forms.ModelChoiceField(queryset=Course.objects.all(), label="Course")


class TraineeFormModel(forms.ModelForm):
    class Meta:
        model = Trainee
        fields = ["name", "age", "degree", "image", "course"]

    def __str__(self):
        return self.name
