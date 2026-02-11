from django.contrib import admin
from .models import SymptomLog, WeeklyCheckIn, ProgressReport, MilestoneAchievement


@admin.register(SymptomLog)
class SymptomLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'log_date', 'digestion_score', 'energy_level', 'sleep_quality', 'mood_score']
    list_filter = ['log_date', 'has_bloating', 'has_gas', 'has_acidity', 'has_constipation', 'primary_craving']
    search_fields = ['user__username', 'other_symptoms']
    date_hierarchy = 'log_date'
    readonly_fields = ['created_at']


@admin.register(WeeklyCheckIn)
class WeeklyCheckInAdmin(admin.ModelAdmin):
    list_display = ['user', 'week_start_date', 'overall_wellness', 'diet_adherence_percentage']
    list_filter = ['week_start_date']
    search_fields = ['user__username', 'improvements', 'challenges']
    date_hierarchy = 'week_start_date'
    readonly_fields = ['created_at']


@admin.register(ProgressReport)
class ProgressReportAdmin(admin.ModelAdmin):
    list_display = ['user', 'report_start_date', 'report_end_date', 'avg_digestion_score', 'avg_energy_level', 'needs_recommendation_update']
    list_filter = ['needs_recommendation_update', 'report_start_date']
    search_fields = ['user__username', 'positive_changes']
    readonly_fields = ['generated_at']


@admin.register(MilestoneAchievement)
class MilestoneAchievementAdmin(admin.ModelAdmin):
    list_display = ['user', 'milestone_type', 'title', 'achieved_at']
    list_filter = ['milestone_type', 'achieved_at']
    search_fields = ['user__username', 'title', 'description']
    readonly_fields = ['achieved_at']
