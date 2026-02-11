from django.urls import path
from . import views

app_name = 'user_profiles'

urlpatterns = [
    path('setup/', views.profile_setup, name='setup'),
    path('view/', views.profile_view, name='detail'),
    path('test-reminder/', views.test_reminder, name='test_reminder'),
]
