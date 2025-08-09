import pytest
from django.urls import reverse
from interview.order.models import Order, OrderTag
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage


@pytest.fixture
def sample_tag_with_orders(db):
    """Create a tag with 2 orders for testing."""
    inventory_type = InventoryType.objects.create(name="Test Type")
    inventory_language = InventoryLanguage.objects.create(name="Test Language")
    inventory = Inventory.objects.create(
        name="Test Inventory",
        type=inventory_type,
        language=inventory_language,
        metadata={}
    )
    tag = OrderTag.objects.create(name="Test Tag")
    orders = [
        Order.objects.create(
            inventory=inventory,
            start_date="2025-08-01",
            embargo_date="2025-08-30"
        ),
        Order.objects.create(
            inventory=inventory,
            start_date="2025-08-02",
            embargo_date="2025-08-31"
        )
    ]
    tag.orders.set(orders)
    return tag, orders


@pytest.mark.django_db
def test_tag_orders_list(client, sample_tag_with_orders):
    """Test listing orders for a valid tag."""
    tag, orders = sample_tag_with_orders
    url = reverse('tag-orders-list', kwargs={'id': tag.id})
    response = client.get(url)
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]['inventory']['name'] == 'Test Inventory'


@pytest.mark.django_db
def test_tag_orders_list_not_found(client):
    """Test listing orders for a non-existent tag."""
    url = reverse('tag-orders-list', kwargs={'id': 999})
    response = client.get(url)
    assert response.status_code == 404