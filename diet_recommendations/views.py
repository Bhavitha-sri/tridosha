from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Food, GuidelineTemplate
from .utils import get_personalized_recommendations, get_dosha_status

@login_required
def diet_dashboard(request):
    """Main diet recommendation dashboard"""
    recommendations = get_personalized_recommendations(request.user)
    dosha_status = get_dosha_status(request.user)
    
    if not dosha_status:
        return redirect('dosha_assessment:quiz_intro')
        
    # Get general guidelines for primary dosha
    guidelines = GuidelineTemplate.objects.filter(dosha=dosha_status['primary']).first()
    
    context = {
        'recommendations': recommendations,
        'dosha_status': dosha_status,
        'guidelines': guidelines,
        'current_tab': 'dashboard'
    }
    return render(request, 'diet_recommendations/dashboard.html', context)

@login_required
def food_list(request):
    """Searchable list of foods with statuses"""
    recommendations = get_personalized_recommendations(request.user)
    dosha_status = get_dosha_status(request.user)
    
    # Flatten list for searching/filtering
    all_foods = []
    if recommendations:
        for status, items in recommendations.items():
            for item in items:
                item['status'] = status
                all_foods.append(item)
    
    # Simple search
    query = request.GET.get('q')
    if query:
        all_foods = [f for f in all_foods if query.lower() in f['food'].name.lower()]
        
    # Group by category for display
    foods_by_group = {}
    for item in all_foods:
        group = item['food'].get_food_group_display()
        if group not in foods_by_group:
            foods_by_group[group] = []
        foods_by_group[group].append(item)
        
    context = {
        'foods_by_group': foods_by_group,
        'dosha_status': dosha_status,
        'current_tab': 'food_list'
    }
    return render(request, 'diet_recommendations/food_list.html', context)

@login_required
def food_detail(request, food_id):
    """Detailed view for a specific food"""
    food = get_object_or_404(Food, id=food_id)
    dosha_status = get_dosha_status(request.user)
    
    # Calculate specific suitability
    from .utils import calculate_food_score
    try:
        season = request.user.userprofile.current_season
    except:
        season = None
        
    score = calculate_food_score(food, dosha_status, season)
    
    suitability = "Moderate"
    css_class = "warning"
    if score >= 1.5:
        suitability = "Highly Recommended"
        css_class = "success"
    elif score <= -1.5:
        suitability = "Best to Avoid"
        css_class = "danger"
        
    context = {
        'food': food,
        'suitability': suitability,
        'css_class': css_class,
        'dosha_status': dosha_status
    }
    return render(request, 'diet_recommendations/food_detail.html', context)
