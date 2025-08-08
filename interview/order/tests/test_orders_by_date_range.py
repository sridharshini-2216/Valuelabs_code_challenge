import pytest
from django.test import Client
import datetime
from interview.order.models import Order
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage

@pytest.fixture
def client():
    return Client()

@pytest.fixture
def setup_orders():
    # Create Inventory dependencies
    inventory_type = InventoryType.objects.create(name="Type1")
    inventory_language = InventoryLanguage.objects.create(name="English")
    inventory = Inventory.objects.create(
        name="Test Item",
        type=inventory_type,
        language=inventory_language,
        metadata={}
    )
    # Create Orders
    Order.objects.create(
        inventory=inventory,
        start_date=datetime.date(2025, 8, 5),
        embargo_date=datetime.date(2025, 8, 8),
        is_active=True
    )
    Order.objects.create(
        inventory=inventory,
        start_date=datetime.date(2025, 8, 15),
        embargo_date=datetime.date(2025, 8, 20),
        is_active=True
    )

@pytest.mark.django_db
def test_orders_by_date_range(client, setup_orders):
    response = client.get('/orders/by-date-range/?start_date=2025-08-01&embargo_date=2025-08-10')
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1, "Should return one order within the date range"

@pytest.mark.django_db
def test_missing_date_params(client, setup_orders):
    response = client.get('/orders/by-date-range/')
    assert response.status_code == 400
    assert "Both 'start_date' and 'embargo_date' are required" in response.json()['error']

@pytest.mark.django_db
def test_invalid_date_format(client, setup_orders):
    response = client.get('/orders/by-date-range/?start_date=2025-13-01&embargo_date=2025-08-10')
    assert response.status_code == 400
    assert "Invalid date format" in response.json()['error']