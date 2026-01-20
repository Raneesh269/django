from django import forms
from patient.models import Patient

class PatientForm(forms.ModelForm):
    class Meta:
        model=Patient
        fields=["patient_code",
        "name",
        "dob",
        'gender',
        'phone',
        'address',
        ]