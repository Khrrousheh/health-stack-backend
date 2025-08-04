import pytest
from core.models import User
from django.core.exceptions import ValidationError

@pytest.mark.django_db
def test_create_valid_user():
    user = User.objects.create_user(username="doctor1", password="pass", role="gp")
    assert user.role == "gp"

@pytest.mark.django_db
def test_invalid_role_raises_error():
    user = User(username="baduser", role="hacker")
    with pytest.raises(ValidationError):
        user.full_clean()
