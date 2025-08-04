from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('patient', 'Patient'),
        ('gp', 'General Practitioner'),
        ('physician', 'Physician'),
        ('nutritionist', 'Nutritionist'),
        ('lab', 'Lab Technician'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def clean(self):
        if self.role not in dict(self.ROLE_CHOICES):
            raise ValidationError("Invalid role.")

    def __str__(self):
        return f"{self.username} ({self.role})"
