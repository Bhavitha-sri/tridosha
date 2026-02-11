from django.urls import path
from . import views

app_name = 'progress_tracking'

urlpatterns = [
    path('', views.tracking_dashboard, name='dashboard'),
    path('log/', views.log_symptoms, name='log_symptoms'),
    path('check-in/', views.weekly_checkin, name='weekly_checkin'),
    path('history/', views.progress_history, name='history'),
    path('report/<int:report_id>/', views.report_detail, name='report_detail'),
    path('dashboard/', views.tracking_dashboard, name='dashboard'), # Added explicit dashboard for navigation safety
]
