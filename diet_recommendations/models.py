from django.db import models
from django.contrib.auth.models import User


class Food(models.Model):
    """Individual foods with their Ayurvedic properties"""
    name = models.CharField(max_length=100, unique=True)
    name_sanskrit = models.CharField(max_length=100, blank=True, help_text="Sanskrit/traditional name")
    
    FOOD_GROUP_CHOICES = [
        ('grains', 'Grains & Cereals'),
        ('legumes', 'Legumes & Pulses'),
        ('vegetables', 'Vegetables'),
        ('fruits', 'Fruits'),
        ('dairy', 'Dairy Products'),
        ('nuts_seeds', 'Nuts & Seeds'),
        ('oils_fats', 'Oils & Fats'),
        ('spices', 'Spices & Herbs'),
        ('sweeteners', 'Sweeteners'),
        ('protein', 'Protein Sources'),
        ('beverages', 'Beverages'),
    ]
    food_group = models.CharField(max_length=20, choices=FOOD_GROUP_CHOICES)
    
    # Dosha effects (-2 = strongly increases, -1 = increases, 0 = neutral, 1 = decreases, 2 = strongly decreases)
    DOSHA_EFFECT_CHOICES = [
        (-2, 'Strongly Increases'),
        (-1, 'Increases'),
        (0, 'Neutral/Balanced'),
        (1, 'Decreases'),
        (2, 'Strongly Decreases'),
    ]
    vata_effect = models.IntegerField(choices=DOSHA_EFFECT_CHOICES, default=0)
    pitta_effect = models.IntegerField(choices=DOSHA_EFFECT_CHOICES, default=0)
    kapha_effect = models.IntegerField(choices=DOSHA_EFFECT_CHOICES, default=0)
    
    # Ayurvedic properties
    TASTE_CHOICES = [
        ('sweet', 'Sweet (Madhura)'),
        ('sour', 'Sour (Amla)'),
        ('salty', 'Salty (Lavana)'),
        ('pungent', 'Pungent (Katu)'),
        ('bitter', 'Bitter (Tikta)'),
        ('astringent', 'Astringent (Kashaya)'),
    ]
    primary_taste = models.CharField(max_length=20, choices=TASTE_CHOICES, blank=True)
    secondary_taste = models.CharField(max_length=20, choices=TASTE_CHOICES, blank=True, null=True)
    
    ENERGY_CHOICES = [
        ('heating', 'Heating (Ushna)'),
        ('cooling', 'Cooling (Shita)'),
        ('neutral', 'Neutral'),
    ]
    energy = models.CharField(max_length=10, choices=ENERGY_CHOICES, default='neutral')
    
    DIGESTIBILITY_CHOICES = [
        ('easy', 'Easy to Digest (Light)'),
        ('moderate', 'Moderate'),
        ('heavy', 'Heavy to Digest'),
    ]
    digestibility = models.CharField(max_length=10, choices=DIGESTIBILITY_CHOICES, default='moderate')
    
    # Seasonal suitability
    good_for_spring = models.BooleanField(default=True)
    good_for_summer = models.BooleanField(default=True)
    good_for_monsoon = models.BooleanField(default=True)
    good_for_autumn = models.BooleanField(default=True)
    good_for_winter = models.BooleanField(default=True)
    
    # Additional info
    description = models.TextField(blank=True, help_text="Beginner-friendly description")
    health_benefits = models.TextField(blank=True)
    image = models.ImageField(upload_to='foods/', blank=True, null=True)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['food_group', 'name']
    
    def __str__(self):
        return self.name


class FoodRecommendation(models.Model):
    """Personalized food recommendations for a user"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_recommendations')
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    
    RECOMMENDATION_CHOICES = [
        ('favor', 'Favor - Include regularly'),
        ('moderate', 'Moderate - Consume occasionally'),
        ('limit', 'Limit - Reduce intake'),
        ('avoid', 'Avoid - Eliminate or minimize'),
    ]
    recommendation_type = models.CharField(max_length=10, choices=RECOMMENDATION_CHOICES)
    
    # Reasoning for the recommendation
    reasoning = models.TextField(help_text="Why this recommendation (for user education)")
    
    # Based on
    based_on_dosha = models.BooleanField(default=True)
    based_on_season = models.BooleanField(default=False)
    based_on_health_goal = models.BooleanField(default=False)
    based_on_imbalance = models.BooleanField(default=False)
    
    priority = models.IntegerField(default=1, help_text="Display priority")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'food']
        ordering = ['recommendation_type', 'priority']
    
    def __str__(self):
        return f"{self.user.username} - {self.recommendation_type}: {self.food.name}"


class GuidelineTemplate(models.Model):
    """Portion and timing guidelines for different doshas"""
    dosha = models.CharField(max_length=10, choices=[
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
    ])
    
    # Meal timing
    breakfast_time = models.TimeField(help_text="Recommended breakfast time")
    lunch_time = models.TimeField(help_text="Recommended lunch time")
    dinner_time = models.TimeField(help_text="Recommended dinner time")
    
    # Meal composition
    breakfast_description = models.TextField(help_text="What breakfast should look like")
    lunch_description = models.TextField(help_text="What lunch should look like")
    dinner_description = models.TextField(help_text="What dinner should look like")
    
    # Portion guidance
    meal_size_guidance = models.TextField(help_text="General portion size recommendations")
    
    # Eating habits
    eating_habits_tips = models.TextField(help_text="How to eat (pace, mindfulness, etc.)")
    
    # Hydration
    water_intake_guidance = models.TextField(help_text="Water consumption advice")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['dosha']
    
    def __str__(self):
        return f"{self.get_dosha_display()} Guidelines"
