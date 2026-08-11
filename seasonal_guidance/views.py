from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import SeasonalGuidance, DailyRoutine

def guidance_dashboard(request):
    """Main guidance dashboard"""
    from .utils import get_current_season_key
    now = timezone.localtime(timezone.now())
    current_season_key = get_current_season_key(now)
    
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
        'current_month': now.strftime('%B')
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
