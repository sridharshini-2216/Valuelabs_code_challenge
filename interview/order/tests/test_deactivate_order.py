import pytest
from django.test import Client
from django.utils import timezone
import datetime
from interview.order.models import Order
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage

@pytest.fixture
def client():
    return Client()

@pytest.fixture
def setup_order():
    # Create required Inventory dependencies
    inventory_type = InventoryType.objects.create(name="Type1")
    inventory_language = InventoryLanguage.objects.create(name="English")
    inventory = Inventory.objects.create(
        name="Test Item",
        type=inventory_type,
        language=inventory_language,
        metadata={}
    )
    # Create Order
    order = Order.objects.create(
        inventory=inventory,
        start_date=datetime.date(2025, 8, 1),
        embargo_date=datetime.date(2025, 8, 10),
        is_active=True
    )
    return order

@pytest.mark.django_db
def test_deactivate_order(client, setup_order):
    response = client.post(f'/orders/deactivate/{setup_order.id}/')
    assert response.status_code == 200
    assert response.json()['message'] == f"Order {setup_order.id} deactivated"
    setup_order.refresh_from_db()
    assert setup_order.is_active is False

@pytest.mark.django_db
def test_deactivate_nonexistent_order(client):
    response = client.post('/orders/deactivate/999/')
    assert response.status_code == 404
    assert "Order with id 999 not found" in response.json()['error']