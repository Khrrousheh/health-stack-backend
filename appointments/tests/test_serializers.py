import pytest
from appointments.serializers import AppointmentSerializer
from core.models import User
from django.utils.timezone import now, timedelta

@pytest.mark.django_db
def test_appointment_serializer_valid():
    patient = User.objects.create_user(username="p1", password="pass", role="patient")
    specialist = User.objects.create_user(username="gp1", password="pass", role="gp")

    data = {
        "patient": patient.id,
        "specialist": specialist.id,
        "scheduled_time": now() + timedelta(days=1),
    }

    serializer = AppointmentSerializer(data=data)
    assert serializer.is_valid(), serializer.errors
