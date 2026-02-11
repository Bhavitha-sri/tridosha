from django.contrib import admin
from .models import Assessment, QuestionCategory, Question, QuestionOption, Answer, DoshaResult


@admin.register(QuestionCategory)
class QuestionCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']
    ordering = ['order']


class QuestionOptionInline(admin.TabularInline):
    model = QuestionOption
    extra = 1
    fields = ['text', 'order', 'vata_tendency', 'pitta_tendency', 'kapha_tendency']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'category', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['text']
    inlines = [QuestionOptionInline]
    ordering = ['category__order', 'order']


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'session_key', 'created_at', 'is_completed', 'primary_dosha', 'vata_score', 'pitta_score', 'kapha_score']
    list_filter = ['is_completed', 'primary_dosha', 'created_at']
    search_fields = ['user__username', 'session_key']
    readonly_fields = ['created_at', 'completed_at', 'vata_score', 'pitta_score', 'kapha_score', 'primary_dosha', 'secondary_dosha']
    date_hierarchy = 'created_at'


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['assessment', 'question', 'selected_option', 'answered_at']
    list_filter = ['answered_at']
    search_fields = ['assessment__user__username']


@admin.register(DoshaResult)
class DoshaResultAdmin(admin.ModelAdmin):
    list_display = ['assessment', 'vata_imbalance', 'pitta_imbalance', 'kapha_imbalance', 'created_at']
    list_filter = ['vata_imbalance', 'pitta_imbalance', 'kapha_imbalance']
    search_fields = ['assessment__user__username']
    readonly_fields = ['created_at']
