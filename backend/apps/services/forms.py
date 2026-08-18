from django import forms
from .models import ServiceBooking

INPUT_CLASS = "w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand"


class ServiceBookingForm(forms.ModelForm):
    class Meta:
        model = ServiceBooking
        fields = [
            "service", "full_name", "phone", "email", "address", "city",
            "preferred_date", "preferred_time_slot", "problem_description",
        ]
        widgets = {
            "service": forms.Select(attrs={"class": INPUT_CLASS}),
            "full_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "phone": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "email": forms.EmailInput(attrs={"class": INPUT_CLASS}),
            "address": forms.Textarea(attrs={"rows": 3, "class": INPUT_CLASS}),
            "city": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "preferred_date": forms.DateInput(attrs={"type": "date", "class": INPUT_CLASS}),
            "preferred_time_slot": forms.Select(attrs={"class": INPUT_CLASS}),
            "problem_description": forms.Textarea(attrs={"rows": 4, "class": INPUT_CLASS}),
        }
