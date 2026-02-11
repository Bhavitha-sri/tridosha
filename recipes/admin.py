from django.contrib import admin
from .models import RecipeTag, Recipe, RecipeIngredient, RecipeFavorite, RecipeReview


@admin.register(RecipeTag)
class RecipeTagAdmin(admin.ModelAdmin):
    list_display = ['name', 'tag_type']
    list_filter = ['tag_type']
    search_fields = ['name']


class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient
    extra = 1
    fields = ['food', 'quantity', 'is_main_ingredient']


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['name', 'meal_type', 'cuisine', 'prep_time_minutes', 'cook_time_minutes', 'servings', 'is_active', 'view_count']
    list_filter = ['meal_type', 'cuisine', 'vata_effect', 'pitta_effect', 'kapha_effect', 'energy', 'digestibility', 'is_vegetarian', 'is_vegan', 'is_active']
    search_fields = ['name', 'description', 'ayurvedic_notes']
    list_editable = ['is_active']
    filter_horizontal = ['tags']
    inlines = [RecipeIngredientInline]
    readonly_fields = ['view_count', 'created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'meal_type', 'cuisine', 'created_by')
        }),
        ('Timing', {
            'fields': ('prep_time_minutes', 'cook_time_minutes', 'servings', 'calories_per_serving')
        }),
        ('Recipe Content', {
            'fields': ('ingredients', 'instructions')
        }),
        ('Dosha Effects', {
            'fields': ('vata_effect', 'pitta_effect', 'kapha_effect')
        }),
        ('Properties', {
            'fields': ('energy', 'digestibility', 'is_vegetarian', 'is_vegan', 'is_gluten_free', 'is_dairy_free')
        }),
        ('Seasonal Suitability', {
            'fields': ('good_for_spring', 'good_for_summer', 'good_for_monsoon', 'good_for_autumn', 'good_for_winter')
        }),
        ('Tags & Media', {
            'fields': ('tags', 'image')
        }),
        ('Notes & Tips', {
            'fields': ('ayurvedic_notes', 'chef_tips')
        }),
        ('Meta', {
            'fields': ('is_active', 'view_count', 'created_at', 'updated_at')
        }),
    )


@admin.register(RecipeFavorite)
class RecipeFavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'recipe', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'recipe__name']


@admin.register(RecipeReview)
class RecipeReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'recipe', 'rating', 'was_helpful', 'created_at']
    list_filter = ['rating', 'was_helpful', 'created_at']
    search_fields = ['user__username', 'recipe__name', 'comment']
    readonly_fields = ['created_at', 'updated_at']
