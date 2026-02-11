from django.contrib import admin
from .models import ShoppingList, ShoppingListItem, PantryStaple


class ShoppingListItemInline(admin.TabularInline):
    model = ShoppingListItem
    extra = 1
    fields = ['item_name', 'quantity', 'category', 'is_checked', 'notes']


@admin.register(ShoppingList)
class ShoppingListAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'meal_plan', 'is_completed', 'created_at']
    list_filter = ['is_completed', 'created_at']
    search_fields = ['user__username', 'name']
    inlines = [ShoppingListItemInline]
    readonly_fields = ['created_at', 'updated_at']


@admin.register(ShoppingListItem)
class ShoppingListItemAdmin(admin.ModelAdmin):
    list_display = ['shopping_list', 'item_name', 'quantity', 'category', 'is_checked']
    list_filter = ['category', 'is_checked']
    search_fields = ['item_name', 'notes']


@admin.register(PantryStaple)
class PantryStapleAdmin(admin.ModelAdmin):
    list_display = ['dosha', 'item_name', 'category', 'priority']
    list_filter = ['dosha', 'category', 'priority']
    search_fields = ['item_name', 'description']
    list_editable = ['priority']
