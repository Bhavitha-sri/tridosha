from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import SeasonalGuidance, DailyRoutine

def guidance_dashboard(request):
    """Main guidance dashboard"""
    # Determine current season based on month (simplified for North Hemisphere/India)
    month = timezone.now().month
    
    # Mapping months to seasons (approximate)
    if month in [3, 4]:
        current_season_key = 'spring'
    elif month in [5, 6]:
        current_season_key = 'summer'
    elif month in [7, 8]:
        current_season_key = 'monsoon'
    elif month in [9, 10]:
        current_season_key = 'autumn'
    elif month in [11, 12]:
        current_season_key = 'early_winter'
    else: # 1, 2
        current_season_key = 'late_winter'
        
    try:
        current_season = SeasonalGuidance.objects.get(season=current_season_key)
    except SeasonalGuidance.DoesNotExist:
        current_season = None
        
    all_seasons = SeasonalGuidance.objects.all()
    all_routines = DailyRoutine.objects.all()
    
    context = {
        'current_season': current_season,
        'all_seasons': all_seasons,
        'all_routines': all_routines,
        'current_month': timezone.now().strftime('%B')
    }
    return render(request, 'seasonal_guidance/dashboard.html', context)

def season_detail(request, season_key):
    """Detailed view of a specific season"""
    season = get_object_or_404(SeasonalGuidance, season=season_key)
    return render(request, 'seasonal_guidance/season_detail.html', {'season': season})

def routine_detail(request, dosha_key):
    """Detailed view of a specific daily routine"""
    routine = get_object_or_404(DailyRoutine, dosha=dosha_key)
    return render(request, 'seasonal_guidance/routine_detail.html', {'routine': routine})
