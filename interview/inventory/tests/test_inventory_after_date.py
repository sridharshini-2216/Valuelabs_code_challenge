import pytest
from django.test import Client
from django.db import connection
import datetime
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage

@pytest.fixture
def client():
    return Client()

@pytest.fixture
def setup_inventory():
    # Create required related objects
    inventory_type = InventoryType.objects.create(name="Type1")
    inventory_language = InventoryLanguage.objects.create(name="English")
    
    # Create Inventory objects
    item1 = Inventory.objects.create(
        name="Item1",
        type=inventory_type,
        language=inventory_language,
        metadata={}
    )
    item2 = Inventory.objects.create(
        name="Item2",
        type=inventory_type,
        language=inventory_language,
        metadata={}
    )
    
    # Set created_at using raw SQL to bypass TimestampedModel
    with connection.cursor() as cursor:
        cursor.execute(
            "UPDATE inventory_inventory SET created_at = %s WHERE id = %s",
            ['2025-08-01 00:00:00+00:00', item1.id]
        )
        cursor.execute(
            "UPDATE inventory_inventory SET created_at = %s WHERE id = %s",
            ['2025-08-02 00:00:00+00:00', item2.id]
        )

@pytest.mark.django_db
def test_list_inventory_after_date(client, setup_inventory):
    response = client.get('/inventory/after-date/?date=2025-08-01')
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1, "Should return one item created after 2025-08-01"

@pytest.mark.django_db
def test_missing_date_param(client, setup_inventory):
    response = client.get('/inventory/after-date/')
    assert response.status_code == 400
    assert "Query parameter 'date' is required" in response.json()['error']

@pytest.mark.django_db
def test_invalid_date_format(client, setup_inventory):
    response = client.get('/inventory/after-date/?date=2025-13-01')
    assert response.status_code == 400
    assert "Invalid date format" in response.json()['error']
