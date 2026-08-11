from django.db.models import Q
from .models import Food, FoodRecommendation
from dosha_assessment.models import Assessment
from user_profiles.models import UserProfile, DietaryPreference

def get_dosha_status(user):
    """
    Get the user's current dosha status from their latest assessment.
    Returns a dictionary with primary/secondary doshas and their scores.
    """
    try:
        latest_assessment = Assessment.objects.filter(
            user=user, 
            is_completed=True
        ).order_by('-completed_at').first()
        
        if not latest_assessment:
            return None
            
        return {
            'primary': latest_assessment.primary_dosha,
            'secondary': latest_assessment.secondary_dosha,
            'scores': {
                'vata': latest_assessment.vata_score,
                'pitta': latest_assessment.pitta_score,
                'kapha': latest_assessment.kapha_score
            }
        }
    except Exception:
        return None

def calculate_food_score(food, dosha_status, season=None):
    """
    Calculate a suitability score for a food item based on dosha and season.
    Score > 0: Good/Favor
    Score close to 0: Neutral/Moderate
    Score < 0: Bad/Avoid
    """
    score = 0
    primary = dosha_status['primary']
    secondary = dosha_status['secondary']
    
    # 1. Dosha Effects (Inverse logic: If food increases dosha, it's bad for that dosha)
    # Effect values: -2 (Strongly Decreases/Good) to +2 (Strongly Increases/Bad)
    
    # Primary Dosha Impact (Weight: 2x)
    if primary == 'vata':
        score += (food.vata_effect * 2)
    elif primary == 'pitta':
        score += (food.pitta_effect * 2)
    elif primary == 'kapha':
        score += (food.kapha_effect * 2)
        
    # Secondary Dosha Impact (Weight: 1x)
    if secondary:
        if secondary == 'vata':
            score += food.vata_effect
        elif secondary == 'pitta':
            score += food.pitta_effect
        elif secondary == 'kapha':
            score += food.kapha_effect
            
    # 2. Seasonal Impact (Weight: 1.5x)
    if season:
        is_good_for_season = False
        if season in ['spring']:
            is_good_for_season = food.good_for_spring
        elif season in ['summer']:
            is_good_for_season = food.good_for_summer
        elif season in ['monsoon']:
            is_good_for_season = food.good_for_monsoon
        elif season in ['autumn', 'early_winter', 'late_winter']:
            is_good_for_season = food.good_for_autumn or food.good_for_winter
            
        if is_good_for_season:
            score += 1.5
        else:
            score -= 1 # Slight penalty if not specifically good for season
            
    return score

def get_personalized_recommendations(user):
    """
    Generate food recommendations for a user.
    Returns processed lists for Favor, Moderate, and Avoid.
    """
    # 1. Get User Context
    dosha_status = get_dosha_status(user)
    if not dosha_status:
        return None
        
    try:
        profile = user.userprofile
        season = profile.current_season
    except UserProfile.DoesNotExist:
        profile = None
        season = None
        
    try:
        diet_prefs = user.dietary_preferences
    except DietaryPreference.DoesNotExist:
        diet_prefs = None
        
    # 2. Filter Base QuerySet (Diet Type & Allergies)
    foods = Food.objects.filter(is_active=True)
    
    if diet_prefs:
        # Filter by Diet Type
        if diet_prefs.diet_type == 'vegan':
            foods = foods.exclude(food_group__in=['dairy', 'meat', 'eggs']) # Simplified grouping
        elif diet_prefs.diet_type == 'vegetarian':
            foods = foods.exclude(food_group__in=['meat', 'fish'])
            
        # Filter by Allergies (Simple exclusion for now)
        # In a real app, this would be more robust relation-based filtering
        if diet_prefs.allergies:
            for allergy in diet_prefs.allergies:
                foods = foods.exclude(name__icontains=allergy)
    
    # 3. Categorize Foods
    recommendations = {
        'favor': [],
        'moderate': [],
        'avoid': []
    }
    
    for food in foods:
        score = calculate_food_score(food, dosha_status, season)
        
        item = {
            'food': food,
            'score': score,
            'reasons': [],
            'dosha_effect': 'Neutral'
        }
        
        # Determine Dosha Effect Description for UI
        primary_attr = f"{dosha_status['primary']}_effect"
        primary_effect = getattr(food, primary_attr)
        
        if primary_effect > 0:
            item['dosha_effect'] = f"Balances {dosha_status['primary'].title()}"
            item['reasons'].append(f"Excellent for balancing {dosha_status['primary'].title()}.")
        elif primary_effect < 0:
            item['dosha_effect'] = f"Increases {dosha_status['primary'].title()}"
            item['reasons'].append(f"May aggravate {dosha_status['primary'].title()} imbalances.")
        
        # Seasonal reason
        if season:
            is_good = False
            if season == 'spring' and food.good_for_spring: is_good = True
            elif season == 'summer' and food.good_for_summer: is_good = True
            elif season == 'monsoon' and food.good_for_monsoon: is_good = True
            elif season in ['autumn', 'early_winter', 'late_winter']:
                if food.good_for_autumn or food.good_for_winter: is_good = True
            
            if is_good:
                item['reasons'].append(f"Perfectly suited for the {season.replace('_', ' ').title()} climate.")
        
        if score >= 1.5:
            recommendations['favor'].append(item)
        elif score <= -1.5:
            recommendations['avoid'].append(item)
        else:
            recommendations['moderate'].append(item)
            
    # Sort by score descending (best first)
    recommendations['favor'].sort(key=lambda x: x['score'], reverse=True)
    recommendations['avoid'].sort(key=lambda x: x['score']) # Worst first (most negative)
    
    return recommendations
