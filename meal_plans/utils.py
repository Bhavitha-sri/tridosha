from datetime import timedelta
import random
import re
from django.db.models import Q
from .models import MealPlan, MealSlot
from recipes.models import Recipe
from diet_recommendations.utils import get_dosha_status

def get_random_recipe(meal_type, dosha_status, user, diet_prefs=None, exclude_ids=[]):
    """
    Find a suitable recipe for a specific meal slot.
    Prioritizes:
    1. Matches Meal Type (Breakfast, Lunch, Dinner)
    2. Matches Primary Dosha (Balances or Neutral)
    3. Matches Diet Preferences (Veg, Vegan, etc.)
    """
    recipes = Recipe.objects.filter(is_active=True, meal_type=meal_type).exclude(id__in=exclude_ids)
    
    # 1. Apply Diet Preferences
    if diet_prefs:
        # 1a. Filter by Diet Type
        if diet_prefs.diet_type == 'vegetarian':
            recipes = recipes.filter(is_vegetarian=True)
        elif diet_prefs.diet_type == 'vegan':
            recipes = recipes.filter(is_vegan=True)
        elif diet_prefs.diet_type == 'gluten_free':
            recipes = recipes.filter(is_gluten_free=True)
            
        # 1b. Filter by Allergies & Disliked Foods (Smart Filtering)
        forbidden_foods = (diet_prefs.allergies or []) + (diet_prefs.disliked_foods or [])
        if forbidden_foods:
            # Exclude recipes that contain any forbidden food (using relational data)
            recipes = recipes.exclude(
                recipe_ingredients__food__name__iregex=r'(' + '|'.join([re.escape(f) for f in forbidden_foods if f]) + ')'
            )

    # 1c. Factor in Health Goals & Medical Flags
    health_goals = user.health_goals.filter(is_active=True).values_list('goal_type', flat=True)
    medical_flags = user.medical_flags.filter(is_active=True).values_list('condition', flat=True)

    if 'weight_loss' in health_goals:
        # Prioritize lower calorie recipes (e.g., under 500 kcal)
        weight_loss_recipes = recipes.filter(calories_per_serving__lt=500)
        if weight_loss_recipes.exists():
            recipes = weight_loss_recipes
            
    if 'diabetes' in medical_flags:
        # Filter out recipes with high sugar (simple check on tags or name for now)
        recipes = recipes.exclude(
            Q(name__icontains='sweet') | Q(name__icontains='sugar') | Q(tags__name__icontains='sweet')
        )
            
    # 2. Filter by Dosha (Primary)
    if dosha_status:
        primary = dosha_status['primary']
        # Try to find specific balancing recipes first
        balancing_recipes = recipes.filter(**{f"{primary}_effect": 'balances'})
        
        if balancing_recipes.exists():
            return random.choice(list(balancing_recipes))
            
        # Fallback to neutral recipes
        neutral_recipes = recipes.filter(**{f"{primary}_effect": 'neutral'})
        if neutral_recipes.exists():
            return random.choice(list(neutral_recipes))
            
    # 3. Fallback: Any recipe of correct meal type (if no specific dosha match found)
    if recipes.exists():
        return random.choice(list(recipes))
        
    return None

def generate_weekly_plan(user, start_date):
    """
    Generates a 7-day meal plan for the user.
    """
    # 1. Get User Context
    dosha_status = get_dosha_status(user)
    try:
        diet_prefs = user.dietary_preferences
    except:
        diet_prefs = None
        
    # 2. Create Meal Plan Container
    end_date = start_date + timedelta(days=6)
    plan_name = f"Week of {start_date.strftime('%b %d')}"
    
    if dosha_status:
        plan_name += f" ({dosha_status['primary'].title()} Plan)"
        
    plan = MealPlan.objects.create(
        user=user,
        name=plan_name,
        start_date=start_date,
        end_date=end_date,
        is_auto_generated=True
    )
    
    # 3. Generate Slots for 7 Days
    meal_types = ['breakfast', 'lunch', 'dinner', 'snack']
    
    # Track used recipes to add variety (try not to repeat too often)
    # Simple logic: keep list of IDs used recently
    used_recipe_ids = []
    
    for day_offset in range(7):
        current_date = start_date + timedelta(days=day_offset)
        
        for m_type in meal_types:
            # Map 'snack' to database constraints if needed, or keep simple
            # Model has 'mid_morning', 'afternoon', 'evening' - let's simplify to just 3 meals + 1 snack for now
            # OR map to model choices exactly.
            
            # Model choices: breakfast, mid_morning, lunch, afternoon, dinner, evening
            # Let's simple generate: Breakfast, Lunch, Dinner
            if m_type == 'snack':
                # Skip snack auto-generation for now to keep it simple, or add just one
                continue
                
            recipe = get_random_recipe(
                meal_type=m_type,
                dosha_status=dosha_status,
                user=user,
                diet_prefs=diet_prefs,
                exclude_ids=used_recipe_ids[-5:] # Don't repeat same recipe in last 5 picks
            )
            
            if recipe:
                MealSlot.objects.create(
                    meal_plan=plan,
                    date=current_date,
                    meal_type=m_type,
                    recipe=recipe
                )
                used_recipe_ids.append(recipe.id)
                
    return plan

