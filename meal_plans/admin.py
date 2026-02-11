from django.contrib import admin
from .models import MealPlan, MealSlot, PlanTemplate, MealReminderLog


class MealSlotInline(admin.TabularInline):
    model = MealSlot
    extra = 0
    fields = ['date', 'meal_type', 'recipe', 'servings', 'is_completed']
    readonly_fields = ['completed_at']


@admin.register(MealPlan)
class MealPlanAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'start_date', 'end_date', 'is_auto_generated', 'created_at']
    list_filter = ['is_auto_generated', 'cuisine_preference', 'start_date']
    search_fields = ['user__username', 'name', 'notes']
    inlines = [MealSlotInline]
    readonly_fields = ['created_at', 'updated_at']


@admin.register(MealSlot)
class MealSlotAdmin(admin.ModelAdmin):
    list_display = ['meal_plan', 'date', 'meal_type', 'recipe', 'servings', 'is_completed']
    list_filter = ['meal_type', 'is_completed', 'date']
    search_fields = ['meal_plan__name', 'recipe__name']
    date_hierarchy = 'date'


@admin.register(PlanTemplate)
class PlanTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'target_dosha', 'duration_days', 'is_active']
    list_filter = ['target_dosha', 'is_active']
    search_fields = ['name', 'description']
    list_editable = ['is_active']
@admin.register(MealReminderLog)
class MealReminderLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'meal_slot', 'sent_at']
    list_filter = ['sent_at']
    search_fields = ['user__username', 'meal_slot__meal_plan__name']
    readonly_fields = ['sent_at']
