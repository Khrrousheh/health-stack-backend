import pytest
from core.models import User
from appointments.models import Appointment
from django.utils.timezone import now, timedelta
from django.core.exceptions import ValidationError

@pytest.mark.django_db
def test_valid_appointment():
    patient = User.objects.create_user(username="pat", password="pass", role="patient")
    gp = User.objects.create_user(username="gp1", password="pass", role="gp")
    appointment = Appointment(patient=patient, specialist=gp, scheduled_time=now() + timedelta(days=1))
    appointment.full_clean()  # Should not raise
    appointment.save()
    assert Appointment.objects.count() == 1

@pytest.mark.django_db
def test_invalid_specialist_role():
    patient = User.objects.create_user(username="pat", password="pass", role="patient")
    invalid_specialist = User.objects.create_user(username="pat2", password="pass", role="patient")  # wrong role
    appointment = Appointment(patient=patient, specialist=invalid_specialist, scheduled_time=now() + timedelta(days=1))
    with pytest.raises(ValidationError):
        appointment.full_clean()
