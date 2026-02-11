from django.contrib import admin
from .models import UserProfile, DietaryPreference, HealthGoal, MedicalFlag


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'sex', 'bmi', 'activity_level', 'is_complete', 'updated_at']
    list_filter = ['sex', 'activity_level', 'climate_zone', 'is_complete']
    search_fields = ['user__username', 'location']
    readonly_fields = ['bmi', 'created_at', 'updated_at']
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Basic Information', {
            'fields': ('age', 'sex', 'height_cm', 'weight_kg', 'bmi', 'activity_level')
        }),
        ('Location & Climate', {
            'fields': ('location', 'climate_zone', 'current_season')
        }),
        ('Status', {
            'fields': ('is_complete', 'created_at', 'updated_at')
        }),
    )


@admin.register(DietaryPreference)
class DietaryPreferenceAdmin(admin.ModelAdmin):
    list_display = ['user', 'diet_type', 'spice_tolerance', 'budget_preference', 'updated_at']
    list_filter = ['diet_type', 'spice_tolerance', 'budget_preference']
    search_fields = ['user__username']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(HealthGoal)
class HealthGoalAdmin(admin.ModelAdmin):
    list_display = ['user', 'goal_type', 'priority', 'is_active', 'created_at']
    list_filter = ['goal_type', 'priority', 'is_active']
    search_fields = ['user__username', 'notes']
    list_editable = ['priority', 'is_active']


@admin.register(MedicalFlag)
class MedicalFlagAdmin(admin.ModelAdmin):
    list_display = ['user', 'condition', 'is_on_medication', 'requires_professional_consult', 'is_active']
    list_filter = ['condition', 'is_on_medication', 'requires_professional_consult', 'is_active']
    search_fields = ['user__username', 'description']
    list_editable = ['is_active']
