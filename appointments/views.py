from django.core.exceptions import PermissionDenied
from rest_framework import viewsets, permissions
from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return Appointment.objects.filter(patient=user)
        elif user.role in ['gp', 'physician', 'nutritionist', 'lab']:
            return Appointment.objects.filter(specialist=user)
        return Appointment.objects.none()

    def perform_create(self, serializer):
        if self.request.user.role != 'patient':
            raise PermissionDenied("Only patients can book appointments.")
        serializer.save(patient=self.request.user)
