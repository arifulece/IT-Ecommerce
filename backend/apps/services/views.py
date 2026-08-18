from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import ServiceItem, ServiceBooking
from .forms import ServiceBookingForm


def service_list(request):
    services = ServiceItem.objects.filter(is_active=True)
    return render(request, "services/service_list.html", {"services": services})


def service_detail(request, slug):
    service = get_object_or_404(ServiceItem, slug=slug, is_active=True)
    return render(request, "services/service_detail.html", {"service": service})


def book_service(request, slug=None):
    initial = {}
    if slug:
        service = get_object_or_404(ServiceItem, slug=slug, is_active=True)
        initial = {"service": service}

    if request.method == "POST":
        form = ServiceBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            if request.user.is_authenticated:
                booking.user = request.user
            booking.save()
            messages.success(
                request,
                "Your service booking has been received. Our technician will call to confirm the schedule.",
            )
            return redirect("services:booking_success", pk=booking.pk)
    else:
        form = ServiceBookingForm(initial=initial)

    return render(request, "services/book_service.html", {"form": form})


def booking_success(request, pk):
    booking = get_object_or_404(ServiceBooking, pk=pk)
    return render(request, "services/booking_success.html", {"booking": booking})
