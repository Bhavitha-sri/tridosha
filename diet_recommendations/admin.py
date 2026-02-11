from django.contrib import admin
from .models import Food, FoodRecommendation, GuidelineTemplate


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ['name', 'food_group', 'vata_effect', 'pitta_effect', 'kapha_effect', 'energy', 'is_active']
    list_filter = ['food_group', 'vata_effect', 'pitta_effect', 'kapha_effect', 'energy', 'primary_taste', 'is_active']
    search_fields = ['name', 'name_sanskrit', 'description']
    list_editable = ['is_active']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'name_sanskrit', 'food_group', 'description', 'health_benefits')
        }),
        ('Dosha Effects', {
            'fields': ('vata_effect', 'pitta_effect', 'kapha_effect')
        }),
        ('Ayurvedic Properties', {
            'fields': ('primary_taste', 'secondary_taste', 'energy', 'digestibility')
        }),
        ('Seasonal Suitability', {
            'fields': ('good_for_spring', 'good_for_summer', 'good_for_monsoon', 'good_for_autumn', 'good_for_winter')
        }),
        ('Status', {
            'fields': ('is_active', 'created_at')
        }),
    )
    readonly_fields = ['created_at']


@admin.register(FoodRecommendation)
class FoodRecommendationAdmin(admin.ModelAdmin):
    list_display = ['user', 'food', 'recommendation_type', 'based_on_dosha', 'created_at']
    list_filter = ['recommendation_type', 'based_on_dosha', 'based_on_season', 'based_on_health_goal']
    search_fields = ['user__username', 'food__name', 'reasoning']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(GuidelineTemplate)
class GuidelineTemplateAdmin(admin.ModelAdmin):
    list_display = ['dosha', 'breakfast_time', 'lunch_time', 'dinner_time']
    list_filter = ['dosha']
    readonly_fields = ['created_at', 'updated_at']
