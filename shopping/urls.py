from django.urls import path
from . import views

app_name = 'shopping'

urlpatterns = [
    path('', views.shopping_dashboard, name='dashboard'),
    path('create/<int:meal_plan_id>/', views.create_list_from_plan, name='create_from_plan'),
    path('list/<int:list_id>/', views.list_detail, name='list_detail'),
    path('list/<int:list_id>/rename/', views.rename_list, name='rename'),
    path('list/<int:list_id>/export/', views.export_list, name='export'),
    path('item/<int:item_id>/toggle/', views.toggle_item, name='toggle_item'),
    path('list/<int:list_id>/add/', views.add_custom_item, name='add_item'),
    path('list/<int:list_id>/add-staple/', views.quick_add_staple, name='add_staple'),
    path('list/<int:list_id>/complete/', views.complete_list, name='complete'),
    path('list/<int:list_id>/delete/', views.delete_list, name='delete'),
]
