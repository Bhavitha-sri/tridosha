from django.urls import path
from . import views

app_name = 'seasonal_guidance'

urlpatterns = [
    path('', views.guidance_dashboard, name='dashboard'),
    path('season/<str:season_key>/', views.season_detail, name='season_detail'),
    path('routine/<str:dosha_key>/', views.routine_detail, name='routine_detail'),
]
