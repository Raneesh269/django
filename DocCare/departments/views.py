from django.shortcuts import render
from departments.models import Department
from django.http import HttpResponse
# Create your views here.
def  addDepartment(request):
    if request.method=="POST":
        department=request.POST['dep']
        desc=request.POST["description"]
        Department(name=department,description=desc).save()
        return HttpResponse("New department added")
    return render(request,"departments/add-department.html")


def AllDepartments(request):
    dep=Department.objects.all()
    return render(request,"departments/all-departments.html",{"departments":dep})