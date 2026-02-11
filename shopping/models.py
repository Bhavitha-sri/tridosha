from django.db import models
from django.contrib.auth.models import User
from meal_plans.models import MealPlan
from recipes.models import Recipe


class ShoppingList(models.Model):
    """Shopping list for groceries"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shopping_lists')
    name = models.CharField(max_length=200, default="My Shopping List")
    
    # Optionally linked to a meal plan
    meal_plan = models.ForeignKey(MealPlan, on_delete=models.SET_NULL, null=True, blank=True, related_name='shopping_lists')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    is_completed = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.name}"


class ShoppingListItem(models.Model):
    """Individual items in a shopping list"""
    shopping_list = models.ForeignKey(ShoppingList, on_delete=models.CASCADE, related_name='items')
    
    item_name = models.CharField(max_length=200)
    quantity = models.CharField(max_length=100, help_text="e.g., '2 cups', '500g'")
    
    CATEGORY_CHOICES = [
        ('produce', 'Fresh Produce'),
        ('grains', 'Grains & Cereals'),
        ('legumes', 'Legumes & Pulses'),
        ('dairy', 'Dairy Products'),
        ('spices', 'Spices & Herbs'),
        ('oils', 'Oils & Ghee'),
        ('nuts_seeds', 'Nuts & Seeds'),
        ('protein', 'Protein Sources'),
        ('beverages', 'Beverages'),
        ('other', 'Other'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    
    # Tracking
    is_checked = models.BooleanField(default=False)
    
    # Optional link to recipe
    from_recipe = models.ForeignKey(Recipe, on_delete=models.SET_NULL, null=True, blank=True)
    
    notes = models.CharField(max_length=200, blank=True, help_text="Brand preference, quality notes, etc.")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['category', 'item_name']
    
    def __str__(self):
        return f"{self.item_name} ({self.quantity})"


class PantryStaple(models.Model):
    """Recommended pantry staples for each dosha"""
    DOSHA_CHOICES = [
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
        ('general', 'General (All Doshas)'),
    ]
    dosha = models.CharField(max_length=10, choices=DOSHA_CHOICES)
    
    item_name = models.CharField(max_length=200)
    
    CATEGORY_CHOICES = [
        ('grains', 'Grains & Cereals'),
        ('legumes', 'Legumes & Pulses'),
        ('spices', 'Spices & Herbs'),
        ('oils', 'Oils & Ghee'),
        ('nuts_seeds', 'Nuts & Seeds'),
        ('sweeteners', 'Sweeteners'),
        ('beverages', 'Beverages/Teas'),
        ('other', 'Other Essentials'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    
    description = models.TextField(help_text="Why this is good for the dosha")
    
    # Priority (1 = must-have, 2 = highly recommended, 3 = nice to have)
    priority = models.IntegerField(default=2, choices=[
        (1, 'Essential'),
        (2, 'Highly Recommended'),
        (3, 'Nice to Have'),
    ])
    
    usage_tips = models.TextField(blank=True, help_text="How to use this ingredient")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['dosha', 'priority', 'category', 'item_name']
        unique_together = ['dosha', 'item_name']
    
    def __str__(self):
        return f"{self.get_dosha_display()} - {self.item_name}"
