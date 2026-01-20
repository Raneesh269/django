from django.shortcuts import render,redirect
from myapp.models import ToDo
from django.http import HttpResponse

# Create your views here.

def home(request):
    todos=ToDo.objects.all()

    context={"name":"Ebin","tasks":todos}
    return render(request,"index.html",context)

def addTask(request):
    if request.method=="POST":
        t=request.POST["task"]
        ToDo(task=t).save()
        return redirect("index")
    return render(request,"add-task.html")

def editTask(request,task_id):
    task=ToDo.objects.get(id=task_id)
    if request.method=="POST":
        t=request.POST["tk"]
        status=request.POST.get("status",False)
        task.task=t
        task.is_completed=status
        task.save()
        return redirect("index")
    return render(request,"edit-task.html",{"todo":task})

def deleteTask(request,task_id):
    task=ToDo.objects.get(id=task_id)
    task.delete()
    return redirect("index")