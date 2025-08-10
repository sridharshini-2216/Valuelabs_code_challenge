import pytest
from django.contrib import admin
from interview.profiles.models import UserProfile
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage, InventoryTag
from interview.order.models import Order, OrderTag


@pytest.mark.django_db
def test_user_profile_instance():
    """Test creating a UserProfile instance and basic methods."""
    user = UserProfile(
        email="test@example.com",
        username="testuser",
        first_name="Test",
        last_name="User",
        is_active=True,
        is_staff=False,
        is_superuser=False,
        is_admin=False
    )
    assert user.email == "test@example.com"
    assert user.username == "testuser"
    assert user.get_full_name() == "Test User"
    assert user.get_username() == "test@example.com"
    assert user.is_authenticated is True  # Instance-level property
    assert user.is_active is True
    assert user.is_staff is False
    assert user.is_superuser is False
    assert user.is_admin is False


@pytest.mark.django_db
def test_superuser_instance():
    """Test creating a superuser instance and basic methods."""
    user = UserProfile(
        email="admin@example.com",
        username="adminuser",
        is_active=True,
        is_staff=True,
        is_superuser=True,
        is_admin=True
    )
    assert user.email == "admin@example.com"
    assert user.username == "adminuser"
    assert user.get_full_name() == "admin@example.com"  # No first/last name
    assert user.get_username() == "admin@example.com"
    assert user.is_authenticated is True  # Instance-level property
    assert user.is_staff is True
    assert user.is_superuser is True
    assert user.is_admin is True
    assert user.is_active is True


@pytest.mark.django_db
def test_admin_registration():
    """Test admin registration for inventory and order models."""
    assert admin.site.is_registered(Inventory)
    assert admin.site.is_registered(InventoryType)
    assert admin.site.is_registered(InventoryLanguage)
    assert admin.site.is_registered(InventoryTag)
    assert admin.site.is_registered(Order)
    assert admin.site.is_registered(OrderTag)

    # Verify admin classes are from correct modules
    inventory_admin = admin.site._registry[Inventory]
    assert inventory_admin.__class__.__module__.startswith('interview.inventory.admin')

    order_admin = admin.site._registry[Order]
    assert order_admin.__class__.__module__.startswith('interview.order.admin')

    ordertag_admin = admin.site._registry[OrderTag]
    assert ordertag_admin.__class__.__module__.startswith('interview.order.admin')