from django import forms
from .models import Order

INPUT_CLASS = "w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-brand"


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "phone", "email", "address", "city", "payment_method", "notes"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "phone": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "email": forms.EmailInput(attrs={"class": INPUT_CLASS}),
            "address": forms.Textarea(attrs={"rows": 3, "class": INPUT_CLASS}),
            "city": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "payment_method": forms.Select(attrs={"class": INPUT_CLASS}),
            "notes": forms.Textarea(attrs={"rows": 2, "class": INPUT_CLASS}),
        }
