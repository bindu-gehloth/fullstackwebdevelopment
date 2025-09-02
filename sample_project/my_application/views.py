from django.shortcuts import render,redirect
from .models import students
# Create your views here.
from .forms import StudentForm

def home(request):
    data = students.objects.all()
    return render(request, 'index.html', {"students_data":data})
    
def create_student(request):
    form = StudentForm()
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    return render(request,'form.html',{"student_form":form})
