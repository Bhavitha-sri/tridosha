import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from recipes.models import Recipe

def update_recipes():
    # Nutrition-focused and Ayurvedic recipes data
    nutrition_recipes = [
        {
            'name': 'Quinoa and Kale Power Bowl',
            'description': 'A high-protein, nutrient-dense bowl perfect for balanced energy.',
            'prep_time_minutes': 15,
            'cook_time_minutes': 20,
            'servings': 2,
            'ingredients': '1 cup Quinoa\n2 cups Kale (chopped)\n1 tbsp Olive oil\n1/2 tsp Cumin\n1/4 tsp Turmeric\nSalt to taste',
            'instructions': '1. Rinse and cook quinoa.\n2. Sauté kale with spices in olive oil.\n3. Mix and serve warm.',
            'calories_per_serving': 350,
            'vata_effect': 'neutral', 'pitta_effect': 'balances', 'kapha_effect': 'balances',
            'energy': 'neutral', 'digestibility': 'easy',
            'meal_type': 'lunch', 'is_vegetarian': True, 'is_vegan': True
        },
        {
            'name': 'Roasted Beetroot and Spinach Salad',
            'description': 'An iron-rich, blood-purifying salad with a sweet and earthy taste.',
            'prep_time_minutes': 10,
            'cook_time_minutes': 30,
            'servings': 2,
            'ingredients': '2 medium Beetroots\n2 cups fresh Spinach\n1 tbsp Pumpkin seeds\nLemon juice and Olive oil dressing',
            'instructions': '1. Roast beetroots until tender.\n2. Slice and serve over spinach.\n3. Top with seeds and dressing.',
            'calories_per_serving': 180,
            'vata_effect': 'balances', 'pitta_effect': 'neutral', 'kapha_effect': 'balances',
            'energy': 'heating', 'digestibility': 'moderate',
            'meal_type': 'snack', 'is_vegetarian': True, 'is_vegan': True
        },
        {
            'name': 'Warm Amaranth Porridge',
            'description': 'A protein-packed ancient grain breakfast for sustained morning energy.',
            'prep_time_minutes': 5,
            'cook_time_minutes': 15,
            'servings': 1,
            'ingredients': '1/2 cup Amaranth grain\n1.5 cups Water or Almond milk\n1 tsp Honey or Maple syrup\nPinch of Cardamom',
            'instructions': '1. Bring amaranth and liquid to a boil.\n2. Simmer until creamy.\n3. Stir in honey and cardamom.',
            'calories_per_serving': 300,
            'vata_effect': 'balances', 'pitta_effect': 'neutral', 'kapha_effect': 'balances',
            'energy': 'heating', 'digestibility': 'easy',
            'meal_type': 'breakfast', 'is_vegetarian': True, 'is_vegan': False
        }
    ]

    for data in nutrition_recipes:
        recipe, created = Recipe.objects.update_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"Created nutrient-dense recipe: {recipe.name}")
        else:
            print(f"Updated recipe with nutritional facts: {recipe.name}")

if __name__ == "__main__":
    update_recipes()
