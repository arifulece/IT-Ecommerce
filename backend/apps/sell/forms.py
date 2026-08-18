from django import forms
from .models import SellRequest

INPUT_CLASS = "w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand"


class SellRequestForm(forms.ModelForm):
    class Meta:
        model = SellRequest
        fields = [
            "device_type", "brand", "model_name", "purchase_year", "condition",
            "description", "expected_price", "full_name", "phone", "email",
            "address", "city", "photo1", "photo2", "photo3",
        ]
        widgets = {
            "device_type": forms.Select(attrs={"class": INPUT_CLASS}),
            "brand": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "model_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "purchase_year": forms.NumberInput(attrs={"class": INPUT_CLASS}),
            "condition": forms.Select(attrs={"class": INPUT_CLASS}),
            "description": forms.Textarea(attrs={"rows": 4, "class": INPUT_CLASS}),
            "expected_price": forms.NumberInput(attrs={"class": INPUT_CLASS}),
            "full_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "phone": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "email": forms.EmailInput(attrs={"class": INPUT_CLASS}),
            "address": forms.Textarea(attrs={"rows": 3, "class": INPUT_CLASS}),
            "city": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "photo1": forms.ClearableFileInput(attrs={"class": "text-sm"}),
            "photo2": forms.ClearableFileInput(attrs={"class": "text-sm"}),
            "photo3": forms.ClearableFileInput(attrs={"class": "text-sm"}),
        }
