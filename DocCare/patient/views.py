from django.shortcuts import render
from patient.forms import PatientForm
from django.http import HttpResponse
# Create your views here.
def add_patient(request):
    if request.method=="POST":
        p_form=PatientForm(request.POST)
        if p_form.is_valid():
            p_form.save()
            return HttpResponse("New Patient added")
    else:
        p_form=PatientForm()
    return render(request,"patient/add_patient.html",{"pf_form":p_form})