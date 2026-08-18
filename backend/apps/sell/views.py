from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import SellRequestForm
from .models import SellRequest


def sell_device(request):
    if request.method == "POST":
        form = SellRequestForm(request.POST, request.FILES)
        if form.is_valid():
            sell_request = form.save(commit=False)
            if request.user.is_authenticated:
                sell_request.user = request.user
            sell_request.save()
            messages.success(
                request,
                "Your device details have been submitted. Our team will contact you within 24 hours with a price offer.",
            )
            return redirect("sell:sell_success", pk=sell_request.pk)
    else:
        form = SellRequestForm()
    return render(request, "sell/sell_device.html", {"form": form})


def sell_success(request, pk):
    sell_request = get_object_or_404(SellRequest, pk=pk)
    return render(request, "sell/sell_success.html", {"sell_request": sell_request})
