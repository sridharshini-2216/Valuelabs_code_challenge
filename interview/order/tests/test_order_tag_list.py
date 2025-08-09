import pytest
from django.urls import reverse
from interview.order.models import Order, OrderTag
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage


@pytest.fixture
def sample_order_with_tags(db):
    """Create an order with 2 tags for testing."""
    inventory_type = InventoryType.objects.create(name="Test Type")
    inventory_language = InventoryLanguage.objects.create(name="Test Language")
    inventory = Inventory.objects.create(
        name="Test Inventory",
        type=inventory_type,
        language=inventory_language,
        metadata={}
    )
    order = Order.objects.create(
        inventory=inventory,
        start_date="2025-08-01",
        embargo_date="2025-08-31"
    )
    tags = [
        OrderTag.objects.create(name=f"Tag {i+1}")
        for i in range(2)
    ]
    order.tags.set(tags)
    return order, tags


@pytest.mark.django_db
def test_order_tags_list(client, sample_order_with_tags):
    """Test listing tags for a valid order."""
    order, tags = sample_order_with_tags
    url = reverse('order-tags-list', kwargs={'id': order.id})
    response = client.get(url)
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]['name'] == 'Tag 1'


@pytest.mark.django_db
def test_order_tags_list_not_found(client):
    """Test listing tags for a non-existent order."""
    url = reverse('order-tags-list', kwargs={'id': 999})
    response = client.get(url)
    assert response.status_code == 400
    assert response.json() == {'error': 'Order Not Found'}