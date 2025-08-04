import pytest
from rest_framework.test import APIClient
from core.models import User
from appointments.models import Appointment
from django.utils.timezone import now, timedelta

@pytest.mark.django_db
def test_patient_can_create_appointment():
    client = APIClient()
    patient = User.objects.create_user(username="pat1", password="pass", role="patient")
    specialist = User.objects.create_user(username="gp1", password="pass", role="gp")

    client.force_authenticate(user=patient)

    response = client.post("/api/appointments/", {
        "specialist": specialist.id,
        "scheduled_time": (now() + timedelta(days=1)).isoformat()
    })

    assert response.status_code == 201
    assert response.data["patient"] == patient.id
