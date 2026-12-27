from django.urls import path
from .views import (
    AppointmentDetailView,
    AppointmentListCreateView,
    ClientCreateView,
    ClientDetailView,
    ClientListView,
    ProfessionalDetailView,
    ProfessionalListCreateView,
    ServiceDetailView,
    ServiceListCreateView,
)

urlpatterns = [
    path("clients/", ClientListView.as_view(), name="client-list"),
    path("clients/create/", ClientCreateView.as_view(), name="client-create"),
    path("clients/<int:pk>/", ClientDetailView.as_view(), name="client-detail"),
    path("services/", ServiceListCreateView.as_view(), name="service-list-create"),
    path(
        "professionals/",
        ProfessionalListCreateView.as_view(),
        name="professional-list-create",
    ),
    path(
        "appointments/",
        AppointmentListCreateView.as_view(),
        name="appointment-list-create",
    ),
    path("services/<int:pk>/", ServiceDetailView.as_view(), name="service-detail"),
    path(
        "professionals/<int:pk>/",
        ProfessionalDetailView.as_view(),
        name="professional-detail",
    ),
    path(
        "appointments/<int:pk>/",
        AppointmentDetailView.as_view(),
        name="appointment-detail",
    ),
]