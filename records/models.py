from django.db import models
from django.core.exceptions import ValidationError
from core.models import User
from appointments.models import Appointment

class MedicalRecord(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'patient'}, related_name='records')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_records')
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    notes = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.patient.role != 'patient':
            raise ValidationError("Medical record must be linked to a patient.")
        if self.created_by and self.created_by.role not in ['gp', 'physician', 'nutritionist', 'lab']:
            raise ValidationError("Only a specialist can create medical records.")

    def __str__(self):
        return f"Record for {self.patient.username} by {self.created_by.username if self.created_by else 'Unknown'}"
