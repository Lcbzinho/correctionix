import pytest
from catalog.models import User

@pytest.mark.django_db
def test_create_user():
    user = User.objects.create(
        email="autorais@example.com",
        username="autorais_user",
        user_pass="segredo123",
        first_name="Ana",
        last_name="Silva",
        country="Brasil",
        state="SP",
        city="São Paulo",
        postal_code="01000-000",
        address="Rua Exemplo, 123"
    )
    assert user.username == "autorais_user"
    assert user.first_name == "Ana"
    assert user.country == "Brasil"
    assert user.city == "São Paulo"
    assert user.id is not None
