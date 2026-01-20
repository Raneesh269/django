from django.urls import path
from doctors import views

app_name="doctors"
urlpatterns=[
    path("add-doctor",views.addDoctor,name="add_doctor"),
    path("all-doctors",views.viewDoctors,name="list_doctors"),
    path("edit-doctor/<int:dr_id>",views.editDoctor,name="edit_doctor")
]