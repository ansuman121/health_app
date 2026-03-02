from django import forms
from .models import EmployeeHealth


class ExcelUploadForm(forms.Form):
    excel_file = forms.FileField(
        required=True,
        error_messages={
            "required": "Please select an Excel file before uploading."
        }
    )

class ClinicalUpdateForm(forms.ModelForm):
    class Meta:
        model = EmployeeHealth
        fields = ["diagnosis", "advice", "fitness_status"]
        widgets = {
            "diagnosis": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "advice": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "fitness_status": forms.Select(
                choices=[
                    ("Fit", "Fit"),
                    ("Unfit", "Unfit"),
                    ("Review Required", "Review Required"),
                ],
                attrs={"class": "form-select"}
            ),
        }