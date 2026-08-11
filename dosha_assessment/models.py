from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Assessment(models.Model):
    """User's dosha assessment attempts"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assessments', null=True, blank=True)
    session_key = models.CharField(max_length=40, null=True, blank=True, help_text="For anonymous users")
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    
    # Calculated results
    vata_score = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    pitta_score = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    kapha_score = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    
    primary_dosha = models.CharField(max_length=10, blank=True, choices=[
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
    ])
    secondary_dosha = models.CharField(max_length=10, blank=True, null=True, choices=[
        ('vata', 'Vata'),
        ('pitta', 'Pitta'),
        ('kapha', 'Kapha'),
    ])
    
    # Imbalance indicators
    has_imbalance = models.BooleanField(default=False)
    imbalance_notes = models.TextField(blank=True, help_text="Detected imbalance patterns")
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        if self.user:
            user_info = self.user.username
        elif self.session_key:
            user_info = f"Anonymous ({self.session_key[:8]})"
        else:
            user_info = "Anonymous (New Session)"
        return f"{user_info} - {timezone.localtime(self.created_at).strftime('%Y-%m-%d')}"
    
    @property
    def primary_dosha_color(self):
        """Returns a bootstrap color class for the primary dosha"""
        mapping = {
            'vata': 'primary',   # Blue/Purple for Air
            'pitta': 'danger',   # Red for Fire
            'kapha': 'success'   # Green for Earth/Water
        }
        return mapping.get(self.primary_dosha, 'secondary')
    
    def calculate_results(self):
        """Calculate dosha percentages from answers"""
        answers = self.answers.all()
        if not answers:
            return
        
        vata_total = 0
        pitta_total = 0
        kapha_total = 0
        
        for answer in answers:
            try:
                # Fetch the option to get the tendency scores
                # We use the selected_option value as an ID to look it up
                from .models import QuestionOption
                option = QuestionOption.objects.get(id=answer.selected_option)
                
                vata_total += answer.question.vata_weight * option.vata_tendency
                pitta_total += answer.question.pitta_weight * option.pitta_tendency
                kapha_total += answer.question.kapha_weight * option.kapha_tendency
            except QuestionOption.DoesNotExist:
                continue
        
        total = vata_total + pitta_total + kapha_total
        if total > 0:
            self.vata_score = int((vata_total / total) * 100)
            self.pitta_score = int((pitta_total / total) * 100)
            self.kapha_score = int((kapha_total / total) * 100)
        
        # Determine primary and secondary dosha
        scores = [
            ('vata', self.vata_score),
            ('pitta', self.pitta_score),
            ('kapha', self.kapha_score),
        ]
        scores.sort(key=lambda x: x[1], reverse=True)
        
        self.primary_dosha = scores[0][0]
        if scores[1][1] > 25:  # Secondary dosha significant if > 25%
            self.secondary_dosha = scores[1][0]
        
        self.is_completed = True
        self.completed_at = timezone.now()
        self.save()


class QuestionCategory(models.Model):
    """Categories for organizing questions"""
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Question Categories"
    
    def __str__(self):
        return self.name


class Question(models.Model):
    """Dosha assessment questions"""
    category = models.ForeignKey(QuestionCategory, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField(help_text="The question text for beginners")
    explanation = models.TextField(blank=True, help_text="Optional explanation for beginners")
    order = models.IntegerField(default=0)
    
    # Dosha weights for scoring (higher = more aligned with that dosha)
    vata_weight = models.FloatField(default=1.0)
    pitta_weight = models.FloatField(default=1.0)
    kapha_weight = models.FloatField(default=1.0)
    
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['category__order', 'order']
    
    def __str__(self):
        return f"{self.category.name}: {self.text[:50]}"


class QuestionOption(models.Model):
    """Answer options for questions"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=200)
    order = models.IntegerField(default=0)
    
    # Dosha tendency scores (1-5 scale)
    vata_tendency = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    pitta_tendency = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    kapha_tendency = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.text


class Answer(models.Model):
    """User's answer to a specific question"""
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.IntegerField(help_text="Selected option value (1-5 typically)")
    answered_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['assessment', 'question']
    
    def __str__(self):
        return f"{self.assessment} - Q{self.question.id}"


class DoshaResult(models.Model):
    """Detailed dosha analysis and recommendations"""
    assessment = models.OneToOneField(Assessment, on_delete=models.CASCADE, related_name='detailed_result')
    
    # Characteristics detected
    body_type_notes = models.TextField(blank=True)
    mental_traits_notes = models.TextField(blank=True)
    digestive_patterns = models.TextField(blank=True)
    
    # Imbalance indicators
    vata_imbalance = models.BooleanField(default=False)
    pitta_imbalance = models.BooleanField(default=False)
    kapha_imbalance = models.BooleanField(default=False)
    
    imbalance_symptoms = models.JSONField(default=list, blank=True, help_text="List of detected symptoms")
    
    # Quick recommendations
    quick_tips = models.TextField(blank=True, help_text="Immediate actionable tips")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Detailed Result for {self.assessment}"
