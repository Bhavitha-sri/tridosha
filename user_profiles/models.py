from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(models.Model):
    """Extended user profile with personal health information"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='userprofile')
    
    # Basic Information
    age = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(120)])
    SEX_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
        ('N', 'Prefer not to say'),
    ]
    sex = models.CharField(max_length=1, choices=SEX_CHOICES)
    
    # Physical Measurements
    height_cm = models.FloatField(validators=[MinValueValidator(50), MaxValueValidator(300)], help_text="Height in centimeters")
    weight_kg = models.FloatField(validators=[MinValueValidator(20), MaxValueValidator(500)], help_text="Weight in kilograms")
    bmi = models.FloatField(blank=True, null=True, help_text="Calculated BMI")
    
    # Activity Level
    ACTIVITY_CHOICES = [
        ('sedentary', 'Sedentary (little or no exercise)'),
        ('light', 'Light (exercise 1-3 days/week)'),
        ('moderate', 'Moderate (exercise 3-5 days/week)'),
        ('active', 'Active (exercise 6-7 days/week)'),
        ('very_active', 'Very Active (intense exercise daily)'),
    ]
    activity_level = models.CharField(max_length=20, choices=ACTIVITY_CHOICES, default='moderate')
    
    # Location & Climate
    location = models.CharField(max_length=100, blank=True, help_text="City/Region")
    CLIMATE_CHOICES = [
        ('tropical', 'Tropical (hot and humid)'),
        ('dry', 'Dry (hot and arid)'),
        ('temperate', 'Temperate (moderate)'),
        ('cold', 'Cold (low temperatures)'),
        ('coastal', 'Coastal (moderate with humidity)'),
    ]
    climate_zone = models.CharField(max_length=20, choices=CLIMATE_CHOICES, blank=True)
    
    # Current Season (can be auto-detected or manual)
    SEASON_CHOICES = [
        ('spring', 'Spring (Vasant - March-May)'),
        ('summer', 'Summer (Grishma - May-July)'),
        ('monsoon', 'Monsoon (Varsha - July-September)'),
        ('autumn', 'Autumn (Sharad - September-November)'),
        ('early_winter', 'Early Winter (Hemant - November-January)'),
        ('late_winter', 'Late Winter (Shishir - January-March)'),
    ]
    current_season = models.CharField(max_length=20, choices=SEASON_CHOICES, blank=True)
    
    # Notifications
    meal_reminders_enabled = models.BooleanField(default=False, help_text="Receive email notifications for scheduled meals")
    reminder_buffer_minutes = models.IntegerField(default=15, help_text="Minutes before meal time to send reminder")
    
    # Profile completion
    is_complete = models.BooleanField(default=False)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    def save(self, *args, **kwargs):
        # Calculate BMI
        if self.height_cm and self.weight_kg:
            height_m = self.height_cm / 100
            self.bmi = round(self.weight_kg / (height_m ** 2), 2)
        
        # Auto-set season if not provided
        if not self.current_season:
            from seasonal_guidance.utils import get_current_season_key
            self.current_season = get_current_season_key()
            
        super().save(*args, **kwargs)
    
    def calculate_completion(self):
        """Check if profile is complete"""
        required_fields = [
            self.age, self.sex, self.height_cm, self.weight_kg,
            self.activity_level, self.location
        ]
        self.is_complete = all(required_fields)
        self.save()
        
    @property
    def primary_dosha(self):
        """Get primary dosha from latest assessment"""
        from django.apps import apps
        Assessment = apps.get_model('dosha_assessment', 'Assessment')
        latest = Assessment.objects.filter(
            user=self.user, 
            is_completed=True
        ).order_by('-completed_at').first()
        
        if latest:
            return latest.primary_dosha
        return None


class DietaryPreference(models.Model):
    """User's dietary preferences and restrictions"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='dietary_preferences')
    
    DIET_TYPE_CHOICES = [
        ('vegetarian', 'Vegetarian'),
        ('vegan', 'Vegan'),
        ('non_vegetarian', 'Non-Vegetarian'),
        ('eggetarian', 'Eggetarian (Vegetarian + Eggs)'),
    ]
    diet_type = models.CharField(max_length=20, choices=DIET_TYPE_CHOICES, default='vegetarian')
    
    # Allergies and Intolerances
    allergies = models.JSONField(default=list, blank=True, help_text="List of food allergies")
    intolerances = models.JSONField(default=list, blank=True, help_text="Food intolerances (lactose, gluten, etc.)")
    
    # Dislikes
    disliked_foods = models.JSONField(default=list, blank=True, help_text="Foods user doesn't like")
    
    # Spice tolerance
    SPICE_CHOICES = [
        ('none', 'No spices/very mild'),
        ('mild', 'Mild'),
        ('moderate', 'Moderate'),
        ('spicy', 'Spicy'),
        ('very_spicy', 'Very Spicy'),
    ]
    spice_tolerance = models.CharField(max_length=20, choices=SPICE_CHOICES, default='moderate')
    
    # Budget
    BUDGET_CHOICES = [
        ('low', 'Budget-friendly'),
        ('moderate', 'Moderate'),
        ('premium', 'Premium'),
    ]
    budget_preference = models.CharField(max_length=20, choices=BUDGET_CHOICES, default='moderate')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Dietary Preferences"


class HealthGoal(models.Model):
    """User's health and wellness goals"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='health_goals')
    
    GOAL_CHOICES = [
        ('weight_loss', 'Weight Loss'),
        ('weight_gain', 'Weight Gain'),
        ('maintain_weight', 'Maintain Healthy Weight'),
        ('improve_digestion', 'Improve Digestion'),
        ('increase_energy', 'Increase Energy Levels'),
        ('better_sleep', 'Better Sleep Quality'),
        ('clear_skin', 'Clear and Healthy Skin'),
        ('reduce_stress', 'Reduce Stress and Anxiety'),
        ('boost_immunity', 'Boost Immunity'),
        ('balance_hormones', 'Balance Hormones'),
        ('improve_focus', 'Improve Mental Focus'),
        ('detoxification', 'Detoxification'),
    ]
    goal_type = models.CharField(max_length=30, choices=GOAL_CHOICES)
    priority = models.IntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(5)], 
                                   help_text="1 = highest priority")
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['priority', '-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.get_goal_type_display()}"


class MedicalFlag(models.Model):
    """Medical conditions and flags that require special attention"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='medical_flags')
    
    CONDITION_CHOICES = [
        ('pregnancy', 'Pregnancy'),
        ('breastfeeding', 'Breastfeeding'),
        ('diabetes', 'Diabetes'),
        ('hypertension', 'High Blood Pressure'),
        ('heart_disease', 'Heart Disease'),
        ('thyroid', 'Thyroid Disorder'),
        ('kidney_disease', 'Kidney Disease'),
        ('liver_disease', 'Liver Disease'),
        ('digestive_disorder', 'Chronic Digestive Disorder'),
        ('autoimmune', 'Autoimmune Condition'),
        ('other', 'Other Chronic Condition'),
    ]
    condition = models.CharField(max_length=30, choices=CONDITION_CHOICES)
    description = models.TextField(blank=True, help_text="Additional details")
    
    # Medications
    is_on_medication = models.BooleanField(default=False)
    medication_details = models.TextField(blank=True)
    
    # Professional consultation
    requires_professional_consult = models.BooleanField(default=True, 
                                                        help_text="Flag for showing consultation disclaimer")
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.get_condition_display()}"
