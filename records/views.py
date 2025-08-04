from rest_framework import viewsets, permissions
from .models import MedicalRecord
from .serializers import MedicalRecordSerializer

class MedicalRecordViewSet(viewsets.ModelViewSet):
    queryset = MedicalRecord.objects.all()
    serializer_class = MedicalRecordSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return MedicalRecord.objects.filter(patient=user)
        elif user.role in ['gp', 'physician', 'nutritionist', 'lab']:
            return MedicalRecord.objects.filter(created_by=user)
        return MedicalRecord.objects.none()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
