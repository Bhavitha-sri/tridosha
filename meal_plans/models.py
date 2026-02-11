from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from recipes.models import Recipe


class MealPlan(models.Model):
    """User's meal plan"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meal_plans')
    name = models.CharField(max_length=200, help_text="e.g., 'Week 1 Vata Balancing'")
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    # Dietary targets
    target_calories_min = models.IntegerField(null=True, blank=True)
    target_calories_max = models.IntegerField(null=True, blank=True)
    
    # Preferences
    CUISINE_CHOICES = [
        ('indian', 'Indian'),
        ('south_indian', 'South Indian'),
        ('north_indian', 'North Indian'),
        ('mixed', 'Mixed Variety'),
    ]
    cuisine_preference = models.CharField(max_length=20, choices=CUISINE_CHOICES, default='mixed')
    
    # Generation settings
    is_auto_generated = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-start_date']
    
    def __str__(self):
        return f"{self.user.username} - {self.name}"


class MealSlot(models.Model):
    """Individual meal slot in a meal plan"""
    meal_plan = models.ForeignKey(MealPlan, on_delete=models.CASCADE, related_name='meal_slots')
    
    date = models.DateField()
    
    MEAL_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('mid_morning', 'Mid-Morning Snack'),
        ('lunch', 'Lunch'),
        ('afternoon', 'Afternoon Snack'),
        ('dinner', 'Dinner'),
        ('evening', 'Evening Snack'),
    ]
    meal_type = models.CharField(max_length=15, choices=MEAL_TYPE_CHOICES)
    
    recipe = models.ForeignKey(Recipe, on_delete=models.SET_NULL, null=True, related_name='used_in_meal_slots')
    
    # Servings adjustment
    servings = models.IntegerField(default=1, validators=[MinValueValidator(1)])
    
    # Custom notes
    notes = models.TextField(blank=True, help_text="Special instructions or modifications")
    
    # Completion tracking
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['date', 'meal_type']
        unique_together = ['meal_plan', 'date', 'meal_type']
    
    def __str__(self):
        return f"{self.date} - {self.get_meal_type_display()}: {self.recipe.name if self.recipe else 'Empty'}"


class PlanTemplate(models.Model):
    """Pre-built meal plan templates for common doshas"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    
    DOSHA_CHOICES = [
        ('vata', 'Vata Dominant'),
        ('pitta', 'Pitta Dominant'),
        ('kapha', 'Kapha Dominant'),
        ('vata_pitta', 'Vata-Pitta'),
        ('pitta_kapha', 'Pitta-Kapha'),
        ('vata_kapha', 'Vata-Kapha'),
        ('balanced', 'Balanced/Tridoshic'),
    ]
    target_dosha = models.CharField(max_length=15, choices=DOSHA_CHOICES)
    
    # Duration
    duration_days = models.IntegerField(default=7, validators=[MinValueValidator(1)])
    
    # Sample meals (JSON structure with meal types and recipe IDs)
    template_structure = models.JSONField(help_text="Template meal structure")
    
    # Guidelines
    usage_instructions = models.TextField(help_text="How to use this template")
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
class MealReminderLog(models.Model):
    """Log of sent meal reminders to avoid duplicates"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    meal_slot = models.ForeignKey(MealSlot, on_delete=models.CASCADE)
    sent_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'meal_slot']
        
    def __str__(self):
        return f"Reminder to {self.user.username} for {self.meal_slot}"
