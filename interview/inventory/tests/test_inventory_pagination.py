import pytest
from django.urls import reverse
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage


@pytest.fixture
def sample_inventory_data(db):
    """Create 6 sample inventory items for basic pagination tests."""
    inventory_type = InventoryType.objects.create(name="Test Type")
    inventory_language = InventoryLanguage.objects.create(name="Test Language")
    for i in range(6):
        Inventory.objects.create(
            name=f"Item {i+1}",
            type=inventory_type,
            language=inventory_language,
            metadata={}
        )


@pytest.mark.django_db
def test_pagination_default(client, sample_inventory_data):
    """Test default pagination: offset=0, limit=3."""
    response = client.get(reverse('inventory_list'))
    assert response.status_code == 200
    assert len(response.context['inventory_items']) == 3
    assert response.context['inventory_items'][0]['name'] == 'Item 1'


@pytest.mark.django_db
def test_pagination_with_offset_and_limit(client, sample_inventory_data):
    """Test pagination with offset=3, limit=3."""
    response = client.get(reverse('inventory_list') + '?offset=3&limit=3')
    assert response.status_code == 200
    assert len(response.context['inventory_items']) == 3
    assert response.context['inventory_items'][0]['name'] == 'Item 4'


@pytest.mark.django_db
def test_pagination_enforced_limit(client, sample_inventory_data):
    """Test requesting limit=5, enforced to limit=3."""
    response = client.get(reverse('inventory_list') + '?offset=0&limit=5')
    assert response.status_code == 200
    assert len(response.context['inventory_items']) == 3  # Enforced to 3
    assert response.context['inventory_items'][0]['name'] == 'Item 1'