from django.contrib import admin
from .models import SeasonalGuidance, DailyRoutine


@admin.register(SeasonalGuidance)
class SeasonalGuidanceAdmin(admin.ModelAdmin):
    list_display = ['season', 'dominant_dosha']
    list_filter = ['season', 'dominant_dosha']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Season Information', {
            'fields': ('season', 'dominant_dosha', 'description')
        }),
        ('Dietary Guidance', {
            'fields': ('foods_to_favor', 'foods_to_avoid', 'recommended_tastes', 'tastes_to_reduce', 'hydration_tips')
        }),
        ('Meal Suggestions', {
            'fields': ('breakfast_suggestions', 'lunch_suggestions', 'dinner_suggestions', 'recommended_spices')
        }),
        ('Lifestyle & Health', {
            'fields': ('lifestyle_tips', 'common_imbalances')
        }),
    )


@admin.register(DailyRoutine)
class DailyRoutineAdmin(admin.ModelAdmin):
    list_display = ['dosha', 'wake_time_recommendation', 'breakfast_time', 'lunch_time', 'dinner_time', 'sleep_time_recommendation']
    list_filter = ['dosha']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Dosha', {
            'fields': ('dosha',)
        }),
        ('Morning Routine', {
            'fields': ('wake_time_recommendation', 'morning_rituals', 'morning_exercise')
        }),
        ('Meal Timing', {
            'fields': ('breakfast_time', 'breakfast_description', 'lunch_time', 'lunch_description', 'dinner_time', 'dinner_description', 'snack_timing')
        }),
        ('Hydration', {
            'fields': ('water_drinking_times',)
        }),
        ('Evening Routine', {
            'fields': ('evening_activities', 'sleep_time_recommendation')
        }),
        ('Eating Habits', {
            'fields': ('eating_pace_tips', 'food_combinations_to_avoid', 'special_tips')
        }),
    )
