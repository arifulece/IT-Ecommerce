from django.urls import path
from . import views

app_name = "services"

urlpatterns = [
    path("", views.service_list, name="service_list"),
    path("book/", views.book_service, name="book_service_generic"),
    path("book/<slug:slug>/", views.book_service, name="book_service"),
    path("success/<int:pk>/", views.booking_success, name="booking_success"),
    path("<slug:slug>/", views.service_detail, name="service_detail"),
]
