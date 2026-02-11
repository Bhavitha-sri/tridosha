"""
URL configuration for tridosha project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    
    # App URLs
    path('dosha/', include('dosha_assessment.urls')),
    path('accounts/', include('accounts.urls')),
    path('profile/', include('user_profiles.urls')),
    path('diet/', include('diet_recommendations.urls')),
    path('recipes/', include('recipes.urls')),
    path('meal-plans/', include('meal_plans.urls')),
    path('shopping/', include('shopping.urls')),
    path('progress/', include('progress_tracking.urls')),
    path('guidance/', include('seasonal_guidance.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
