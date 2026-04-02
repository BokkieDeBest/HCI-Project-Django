from django import forms

from .models import Report


class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ("category", "description", "location", "ward_number")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
        }
