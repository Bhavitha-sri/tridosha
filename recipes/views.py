from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Recipe, RecipeTag, RecipeFavorite
from diet_recommendations.utils import get_dosha_status

@login_required
def recipe_list(request):
    """Browse and filter recipes"""
    recipes_qs = Recipe.objects.filter(is_active=True).order_by('-view_count')
    dosha_status = get_dosha_status(request.user)
    
    # Get user favorite IDs for quick checking
    favorite_recipe_ids = set(RecipeFavorite.objects.filter(user=request.user).values_list('recipe_id', flat=True))
    
    # Filtering
    query = request.GET.get('q')
    meal_type = request.GET.get('meal_type')
    dosha_filter = request.GET.get('dosha')
    diet_type = request.GET.get('diet')
    favorites_only = request.GET.get('favorites') == 'on'
    
    if query:
        recipes_qs = recipes_qs.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) |
            Q(ingredients__icontains=query)
        )
        
    if meal_type:
        recipes_qs = recipes_qs.filter(meal_type=meal_type)
        
    if dosha_filter:
        if dosha_filter == 'vata':
            recipes_qs = recipes_qs.filter(vata_effect__in=['balances', 'neutral'])
        elif dosha_filter == 'pitta':
            recipes_qs = recipes_qs.filter(pitta_effect__in=['balances', 'neutral'])
        elif dosha_filter == 'kapha':
            recipes_qs = recipes_qs.filter(kapha_effect__in=['balances', 'neutral'])
            
    if diet_type:
        if diet_type == 'vegetarian':
            recipes_qs = recipes_qs.filter(is_vegetarian=True)
        elif diet_type == 'vegan':
            recipes_qs = recipes_qs.filter(is_vegan=True)
        elif diet_type == 'gluten_free':
            recipes_qs = recipes_qs.filter(is_gluten_free=True)
            
    if favorites_only:
        recipes_qs = recipes_qs.filter(id__in=favorite_recipe_ids)
            
    # Auto-filter by user's primary dosha if no specific filter is set
    recommended_recipes = []
    if dosha_status and not dosha_filter and not query:
        primary = dosha_status['primary']
        if primary == 'vata':
            recommended = recipes_qs.filter(vata_effect='balances')
        elif primary == 'pitta':
            recommended = recipes_qs.filter(pitta_effect='balances')
        elif primary == 'kapha':
            recommended = recipes_qs.filter(kapha_effect='balances')
        recommended_recipes = recommended[:3]

    for recipe in recipes_qs:
        recipe.ingredients_list = [i.strip() for i in recipe.ingredients.split('\n') if i.strip()]
        recipe.instructions_list = [s.strip() for s in recipe.instructions.split('\n') if s.strip()]
        recipe.is_favorited = recipe.id in favorite_recipe_ids

    # Ensure recommended recipes also have the lists processed
    for recipe in recommended_recipes:
        recipe.ingredients_list = [i.strip() for i in recipe.ingredients.split('\n') if i.strip()]
        recipe.instructions_list = [s.strip() for s in recipe.instructions.split('\n') if s.strip()]
        recipe.is_favorited = recipe.id in favorite_recipe_ids

    # Create a list of all distinct recipes shown on page for modal rendering
    all_displayed_recipes = list(recipes_qs)
    displayed_ids = {r.id for r in all_displayed_recipes}
    for r in recommended_recipes:
        if r.id not in displayed_ids:
            all_displayed_recipes.append(r)
            displayed_ids.add(r.id)
            
    context = {
        'recipes': recipes_qs,
        'dosha_status': dosha_status,
        'recommended_recipes': recommended_recipes,
        'all_displayed_recipes': all_displayed_recipes,
        'active_filters': {
            'meal_type': meal_type,
            'dosha': dosha_filter,
            'diet': diet_type,
            'q': query,
            'favorites': favorites_only
        }
    }
    return render(request, 'recipes/recipe_list.html', context)

@login_required
def recipe_detail(request, recipe_id):
    """Detailed recipe view"""
    recipe = get_object_or_404(Recipe, id=recipe_id)
    dosha_status = get_dosha_status(request.user)
    
    # Check if favorited
    is_favorite = RecipeFavorite.objects.filter(user=request.user, recipe=recipe).exists()
    
    # Increment view count
    recipe.view_count += 1
    recipe.save()
    
    # Instructions processing (split by newlines)
    # Instructions processing (split by newlines and clean up redundant numbering)
    import re
    instructions_raw = [step.strip() for step in recipe.instructions.split('\n') if step.strip()]
    instructions_list = []
    for step in instructions_raw:
        # Remove leading "1. " or "1) " patterns if they exist
        clean_step = re.sub(r'^\d+[\.\)]\s*', '', step)
        instructions_list.append(clean_step)
    ingredients_list = [ing.strip() for ing in recipe.ingredients.split('\n') if ing.strip()]
    
    context = {
        'recipe': recipe,
        'dosha_status': dosha_status,
        'is_favorite': is_favorite,
        'instructions_list': instructions_list,
        'ingredients_list': ingredients_list,
    }
    return render(request, 'recipes/recipe_detail.html', context)

@login_required
def toggle_favorite(request, recipe_id):
    """Toggle favorite status for a recipe"""
    recipe = get_object_or_404(Recipe, id=recipe_id)
    favorite, created = RecipeFavorite.objects.get_or_create(user=request.user, recipe=recipe)
    
    if not created:
        favorite.delete()
        
    next_url = request.GET.get('next')
    if next_url:
        return redirect(next_url)
        
    return redirect('recipes:recipe_list')
