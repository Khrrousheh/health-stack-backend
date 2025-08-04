from django.db import models
from django.core.exceptions import ValidationError
from core.models import User

class Appointment(models.Model):
    patient = models.ForeignKey(
        User, on_delete=models.CASCADE, limit_choices_to={'role': 'patient'}, related_name='appointments'
    )
    specialist = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='assigned_appointments',
        limit_choices_to={'role__in': ['gp', 'physician', 'nutritionist', 'lab']}
    )
    scheduled_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.patient.role != 'patient':
            raise ValidationError("Only users with role 'patient' can be assigned as a patient.")
        if self.specialist.role not in ['gp', 'physician', 'nutritionist', 'lab']:
            raise ValidationError("Invalid specialist role.")

    def __str__(self):
        return f"{self.patient} with {self.specialist} on {self.scheduled_time}"
