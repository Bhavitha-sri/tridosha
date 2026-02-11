from django.db.models import Count
from .models import ShoppingList, ShoppingListItem, PantryStaple
from meal_plans.models import MealPlan
from diet_recommendations.utils import get_dosha_status

def generate_shopping_list(user, meal_plan_id=None):
    """
    Generate a shopping list from a meal plan or create a general one.
    """
    # 1. Get or Create List
    if meal_plan_id:
        try:
            meal_plan = MealPlan.objects.get(id=meal_plan_id, user=user)
            list_name = f"Shopping for {meal_plan.name}"
        except MealPlan.DoesNotExist:
            return None
    else:
        meal_plan = None
        list_name = "My Shopping List"
        
    shopping_list = ShoppingList.objects.create(
        user=user,
        name=list_name,
        meal_plan=meal_plan
    )
    
    # 2. Add Ingredients from Meal Plan
    if meal_plan:
        # Get all recipes in the plan
        slots = meal_plan.meal_slots.all().select_related('recipe')
        
        # Mapping Food.food_group to ShoppingListItem.category
        group_to_cat = {
            'vegetables': 'produce',
            'fruits': 'produce',
            'grains': 'grains',
            'legumes': 'legumes',
            'dairy': 'dairy',
            'nuts_seeds': 'nuts_seeds',
            'oils_fats': 'oils',
            'spices': 'spices',
            'protein': 'protein',
            'beverages': 'beverages',
            'sweeteners': 'other',
        }
        
        # Aggregate ingredients using structured relational data
        consolidated = {}
        
        for slot in slots:
            if not slot.recipe:
                continue
                
            # Use RecipeIngredient model for structured data
            recipe_ings = slot.recipe.recipe_ingredients.all().select_related('food')
            
            for ring in recipe_ings:
                food = ring.food
                key = food.name.lower()
                
                if key in consolidated:
                    # Append quantity text for user to sum manually
                    consolidated[key]['qty_items'].append(ring.quantity)
                    consolidated[key]['recipes'].add(slot.recipe.name)
                else:
                    consolidated[key] = {
                        'name': food.name,
                        'qty_items': [ring.quantity],
                        'category': group_to_cat.get(food.food_group, 'other'),
                        'recipes': {slot.recipe.name}
                    }
                    
        # Create DB Items
        for key, data in consolidated.items():
            # Combine quantity strings
            combined_qty = " + ".join(data['qty_items'])
            
            ShoppingListItem.objects.create(
                shopping_list=shopping_list,
                item_name=data['name'],
                quantity=combined_qty,
                category=data['category'],
                notes=f"For: {', '.join(list(data['recipes'])[:3])}" 
            )

            
    # 3. Add Dosha-Specific Essentials (Optional)
    # Could add checks here to auto-add staples if list is empty
    
    return shopping_list

def get_pantry_staples(user):
    """Get recommended staples based on user's dosha"""
    dosha_status = get_dosha_status(user)
    if not dosha_status:
        return PantryStaple.objects.none()
        
    primary = dosha_status['primary']
    
    return PantryStaple.objects.filter(
        dosha__in=[primary, 'general']
    ).order_by('priority', 'category')
