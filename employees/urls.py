from django.urls import path
from .views import (
    EmployeeListCreateAPIView,
    EmployeeRetrieveUpdateDestroyAPIView
)

urlpatterns = [
    path("employees/", EmployeeListCreateAPIView.as_view(), name="employee-list"),
    path("employees/<int:pk>/", EmployeeRetrieveUpdateDestroyAPIView.as_view(), name="employee-detail"),
]