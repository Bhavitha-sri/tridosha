from django.db import models


class SeasonalGuidance(models.Model):
    """Seasonal diet and lifestyle guidance (Ritucharya)"""
    SEASON_CHOICES = [
        ('spring', 'Spring (Vasant - March-May)'),
        ('summer', 'Summer (Grishma - May-July)'),
        ('monsoon', 'Monsoon (Varsha - July-September)'),
        ('autumn', 'Autumn (Sharad - September-November)'),
        ('early_winter', 'Early Winter (Hemant - November-January)'),
        ('late_winter', 'Late Winter (Shishir - January-March)'),
    ]
    season = models.CharField(max_length=20, choices=SEASON_CHOICES, unique=True)
    
    # General description
    description = models.TextField(help_text="What happens in this season (for beginners)")
    
    # Dominant dosha
    DOSHA_CHOICES = [
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
    ]
    dominant_dosha = models.CharField(max_length=10, choices=DOSHA_CHOICES)
    
    # Dietary guidance
    foods_to_favor = models.TextField(help_text="Foods that balance this season")
    foods_to_avoid = models.TextField(help_text="Foods that may aggravate imbalances")
    
    # Tastes
    recommended_tastes = models.CharField(max_length=200, help_text="e.g., Sweet, Sour, Salty")
    tastes_to_reduce = models.CharField(max_length=200, help_text="e.g., Bitter, Astringent")
    
    # Hydration
    hydration_tips = models.TextField(help_text="Water and beverage recommendations")
    
    # Meal suggestions
    breakfast_suggestions = models.TextField(blank=True)
    lunch_suggestions = models.TextField(blank=True)
    dinner_suggestions = models.TextField(blank=True)
    
    # Spice recommendations
    recommended_spices = models.TextField(help_text="Spices to use more in this season")
    
    # General lifestyle
    lifestyle_tips = models.TextField(blank=True, help_text="Sleep, exercise, daily routine tips")
    
    # What to watch out for
    common_imbalances = models.TextField(help_text="Common health issues in this season")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Seasonal Guidance"
    
    def __str__(self):
        return f"{self.get_season_display()}"


class DailyRoutine(models.Model):
    """Daily routine guidance (Dinacharya)"""
    DOSHA_CHOICES = [
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
        ('general', 'General (All Doshas)'),
    ]
    dosha = models.CharField(max_length=10, choices=DOSHA_CHOICES, unique=True)
    
    # Morning routine
    wake_time_recommendation = models.CharField(max_length=50, help_text="e.g., 'Before sunrise (6:00 AM)'")
    morning_rituals = models.TextField(help_text="Morning cleansing, tongue scraping, oil pulling, etc.")
    morning_exercise = models.TextField(help_text="Exercise recommendations")
    
    # Meal timing
    breakfast_time = models.CharField(max_length=50)
    breakfast_description = models.TextField()
    
    lunch_time = models.CharField(max_length=50)
    lunch_description = models.TextField()
    
    dinner_time = models.CharField(max_length=50)
    dinner_description = models.TextField()
    
    # Hydration schedule
    water_drinking_times = models.TextField(help_text="When and how much to drink water")
    
    # Snack guidance
    snack_timing = models.TextField(blank=True)
    
    # Evening routine
    evening_activities = models.TextField(help_text="Wind-down activities")
    sleep_time_recommendation = models.CharField(max_length=50, help_text="e.g., '10:00 PM'")
    
    # Eating habits
    eating_pace_tips = models.TextField(help_text="How to eat mindfully")
    food_combinations_to_avoid = models.TextField(blank=True, help_text="Common incompatible food combinations")
    
    # Additional tips
    special_tips = models.TextField(blank=True, help_text="Dosha-specific lifestyle tips")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Daily Routines"
    
    def __str__(self):
        return f"{self.get_dosha_display()} Daily Routine"
