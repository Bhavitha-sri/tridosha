from django import forms
from .models import UserProfile, DietaryPreference, HealthGoal, MedicalFlag

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['profile_picture', 'age', 'sex', 'height_cm', 'weight_kg', 'activity_level', 'location', 'climate_zone', 'current_season', 'meal_reminders_enabled', 'reminder_buffer_minutes']
        widgets = {
            'profile_picture': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Years'}),
            'height_cm': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'cm'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'kg'}),
            'sex': forms.Select(attrs={'class': 'form-select'}),
            'activity_level': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City/Region'}),
            'climate_zone': forms.Select(attrs={'class': 'form-select'}),
            'current_season': forms.Select(attrs={'class': 'form-select'}),
            'meal_reminders_enabled': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'reminder_buffer_minutes': forms.NumberInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'profile_picture': 'Profile Picture',
            'height_cm': 'Height (cm)',
            'weight_kg': 'Weight (kg)',
        }

class DietaryPreferenceForm(forms.ModelForm):
    class Meta:
        model = DietaryPreference
        fields = ['diet_type', 'spice_tolerance', 'budget_preference']
        widgets = {
            'diet_type': forms.Select(attrs={'class': 'form-select'}),
            'spice_tolerance': forms.Select(attrs={'class': 'form-select'}),
            'budget_preference': forms.Select(attrs={'class': 'form-select'}),
        }

class HealthGoalForm(forms.ModelForm):
    class Meta:
        model = HealthGoal
        fields = ['goal_type', 'priority', 'notes']
        widgets = {
            'goal_type': forms.Select(attrs={'class': 'form-select'}),
            'priority': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class MedicalFlagForm(forms.ModelForm):
    class Meta:
        model = MedicalFlag
        fields = ['condition', 'description', 'is_on_medication', 'medication_details']
        widgets = {
            'condition': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_on_medication': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'medication_details': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
