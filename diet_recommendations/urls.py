from django.urls import path
from . import views

app_name = 'diet_recommendations'

urlpatterns = [
    path('', views.diet_dashboard, name='dashboard'),
    path('foods/', views.food_list, name='food_list'),
    path('foods/<int:food_id>/', views.food_detail, name='food_detail'),
]
