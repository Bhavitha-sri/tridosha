from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class SymptomLog(models.Model):
    """Daily symptom and wellness tracking"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='symptom_logs')
    log_date = models.DateField(default=timezone.now)
    
    # Digestion (1-5 scale: 1 = poor, 5 = excellent)
    digestion_score = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1 = Very Poor, 5 = Excellent"
    )
    has_bloating = models.BooleanField(default=False)
    has_gas = models.BooleanField(default=False)
    has_acidity = models.BooleanField(default=False)
    has_constipation = models.BooleanField(default=False)
    has_loose_stools = models.BooleanField(default=False)
    
    # Energy (1-5 scale)
    energy_level = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1 = Very Low, 5 = Very High"
    )
    
    # Sleep (1-5 scale)
    sleep_quality = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1 = Very Poor, 5 = Excellent"
    )
    sleep_hours = models.FloatField(null=True, blank=True)
    
    # Skin condition (1-5 scale)
    skin_condition = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1 = Very Poor, 5 = Clear and Healthy",
        null=True,
        blank=True
    )
    
    # Cravings
    CRAVING_CHOICES = [
        ('none', 'No Cravings'),
        ('sweet', 'Sweet Foods'),
        ('salty', 'Salty Foods'),
        ('spicy', 'Spicy Foods'),
        ('sour', 'Sour Foods'),
        ('heavy', 'Heavy/Oily Foods'),
    ]
    primary_craving = models.CharField(max_length=10, choices=CRAVING_CHOICES, default='none')
    
    # Mood/Stress (1-5 scale: 1 = very stressed, 5 = very calm)
    mood_score = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1 = Very Stressed/Anxious, 5 = Very Calm/Happy"
    )
    
    # Mental clarity (1-5 scale)
    mental_clarity = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="1 = Very Foggy, 5 = Very Clear",
        null=True,
        blank=True
    )
    
    # Additional symptoms
    other_symptoms = models.TextField(blank=True, help_text="Any other symptoms or notes")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-log_date']
        unique_together = ['user', 'log_date']
    
    def __str__(self):
        return f"{self.user.username} - {self.log_date}"


class WeeklyCheckIn(models.Model):
    """More detailed weekly check-in"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='weekly_checkins')
    week_start_date = models.DateField()
    week_end_date = models.DateField()
    
    # Overall wellness (1-10 scale)
    overall_wellness = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text="1 = Poor, 10 = Excellent"
    )
    
    # Diet adherence
    diet_adherence_percentage = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Percentage of recommendations followed"
    )
    
    # Improvements noticed
    improvements = models.TextField(blank=True, help_text="What improved this week?")
    
    # Challenges faced
    challenges = models.TextField(blank=True, help_text="What was difficult?")
    
    # Goals for next week
    next_week_goals = models.TextField(blank=True)
    
    # Weight tracking (optional)
    current_weight_kg = models.FloatField(null=True, blank=True)
    
    # Questions for practitioner
    questions = models.TextField(blank=True, help_text="Questions to discuss with Ayurvedic practitioner")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-week_start_date']
    
    def __str__(self):
        return f"{self.user.username} - Week of {self.week_start_date}"


class ProgressReport(models.Model):
    """Analytics and progress summary"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress_reports')
    
    report_start_date = models.DateField()
    report_end_date = models.DateField()
    
    # Aggregated metrics
    avg_digestion_score = models.FloatField(null=True, blank=True)
    avg_energy_level = models.FloatField(null=True, blank=True)
    avg_sleep_quality = models.FloatField(null=True, blank=True)
    avg_mood_score = models.FloatField(null=True, blank=True)
    
    # Symptom trends
    symptom_trends = models.JSONField(default=dict, blank=True, help_text="Trends in specific symptoms")
    
    # Insights
    positive_changes = models.TextField(blank=True, help_text="Auto-generated or manual positive observations")
    areas_for_improvement = models.TextField(blank=True)
    
    # Recommendations adjustment flag
    needs_recommendation_update = models.BooleanField(default=False)
    
    generated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-report_start_date']
    
    def __str__(self):
        return f"{self.user.username} - Progress Report ({self.report_start_date} to {self.report_end_date})"


class MilestoneAchievement(models.Model):
    """Tracking user achievements and milestones"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='achievements')
    
    MILESTONE_CHOICES = [
        ('first_assessment', 'Completed First Dosha Assessment'),
        ('week_1', 'Completed 1 Week of Tracking'),
        ('week_4', 'Completed 1 Month of Tracking'),
        ('consistent_tracking', '7 Days Consecutive Tracking'),
        ('diet_adherence_high', '90%+ Diet Adherence for a Week'),
        ('improved_digestion', 'Improved Digestion Score'),
        ('improved_energy', 'Improved Energy Levels'),
        ('improved_sleep', 'Improved Sleep Quality'),
        ('custom', 'Custom Milestone'),
    ]
    milestone_type = models.CharField(max_length=30, choices=MILESTONE_CHOICES)
    
    title = models.CharField(max_length=100)
    description = models.TextField()
    
    achieved_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-achieved_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"
