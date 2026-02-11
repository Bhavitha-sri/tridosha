from django.urls import path
from . import views

app_name = 'meal_plans'

urlpatterns = [
    path('', views.meal_plan_dashboard, name='dashboard'),
    path('generate/', views.create_plan, name='create_plan'),
    path('print/<int:plan_id>/', views.print_plan, name='print_plan'),
]
