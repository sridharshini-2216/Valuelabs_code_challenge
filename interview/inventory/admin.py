from django.contrib import admin
from interview.inventory.models import Inventory, InventoryType, InventoryLanguage, InventoryTag


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    """Admin configuration for Inventory model."""
    list_display = ('name', 'type', 'language', 'created_at')
    list_filter = ('type', 'language')
    search_fields = ('name',)


@admin.register(InventoryType)
class InventoryTypeAdmin(admin.ModelAdmin):
    """Admin configuration for InventoryType model."""
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(InventoryLanguage)
class InventoryLanguageAdmin(admin.ModelAdmin):
    """Admin configuration for InventoryLanguage model."""
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(InventoryTag)
class InventoryTagAdmin(admin.ModelAdmin):
    """Admin configuration for InventoryTag model."""
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)