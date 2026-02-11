from django import forms
from .models import SymptomLog, WeeklyCheckIn

class SymptomLogForm(forms.ModelForm):
    class Meta:
        model = SymptomLog
        fields = [
            'digestion_score', 'has_bloating', 'has_gas', 'has_acidity', 'has_constipation', 'has_loose_stools',
            'energy_level', 'sleep_quality', 'sleep_hours', 'skin_condition',
            'primary_craving', 'mood_score', 'mental_clarity', 'other_symptoms'
        ]
        widgets = {
            'digestion_score': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '5', 'class': 'form-range'}),
            'energy_level': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '5', 'class': 'form-range'}),
            'sleep_quality': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '5', 'class': 'form-range'}),
            'skin_condition': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '5', 'class': 'form-range'}),
            'mood_score': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '5', 'class': 'form-range'}),
            'mental_clarity': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '5', 'class': 'form-range'}),
            'other_symptoms': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'sleep_hours': forms.NumberInput(attrs={'step': '0.5', 'class': 'form-control'}),
        }

class WeeklyCheckInForm(forms.ModelForm):
    class Meta:
        model = WeeklyCheckIn
        fields = [
            'overall_wellness', 'diet_adherence_percentage',
            'improvements', 'challenges', 'next_week_goals',
            'current_weight_kg', 'questions'
        ]
        widgets = {
            'overall_wellness': forms.NumberInput(attrs={'type': 'range', 'min': '1', 'max': '10', 'class': 'form-range'}),
            'diet_adherence_percentage': forms.NumberInput(attrs={'type': 'range', 'min': '0', 'max': '100', 'class': 'form-range'}),
            'improvements': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'challenges': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'next_week_goals': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'questions': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'current_weight_kg': forms.NumberInput(attrs={'step': '0.1', 'class': 'form-control'}),
        }
