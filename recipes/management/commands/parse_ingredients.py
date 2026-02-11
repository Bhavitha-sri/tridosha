
from django.core.management.base import BaseCommand
from recipes.models import Recipe, RecipeIngredient
from diet_recommendations.models import Food
import re

class Command(BaseCommand):
    help = 'Parse recipe ingredients and link to Food models'

    def handle(self, *args, **kwargs):
        self.stdout.write('Parsing ingredients...')
        
        recipes = Recipe.objects.all()
        foods = Food.objects.all()
        
        # Create a map of food names to Food objects for faster lookup
        # normalizing to lowercase for matching
        food_map = {f.name.lower(): f for f in foods}
        
        updated_count = 0
        
        for recipe in recipes:
            # Clear existing links to avoid duplicates if re-run
            recipe.recipe_ingredients.all().delete()
            
            ingredients_text = recipe.ingredients
            if not ingredients_text:
                continue
                
            lines = [line.strip() for line in ingredients_text.split('\n') if line.strip()]
            
            for line in lines:
                # Simple logic: check if any food name matches the line
                matched_food = None
                
                # Sort food keys by length descending to match longest name first
                # e.g. match "Sweet Potato" before "Potato"
                sorted_keys = sorted(food_map.keys(), key=len, reverse=True)
                
                for key in sorted_keys:
                    # Check for whole word matches to avoid "rice" matching "price"
                    pattern = r'\b' + re.escape(key) + r'\b'
                    if re.search(pattern, line.lower()):
                        matched_food = food_map[key]
                        break
                
                if matched_food:
                    RecipeIngredient.objects.create(
                        recipe=recipe,
                        food=matched_food,
                        quantity=line, # Store the whole line as quantity/description for now
                        is_main_ingredient=True # Default to true for simplicity
                    )
            
            updated_count += 1
            
        self.stdout.write(self.style.SUCCESS(f'Successfully parsed ingredients for {updated_count} recipes'))
