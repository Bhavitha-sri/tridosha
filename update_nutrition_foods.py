import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from diet_recommendations.models import Food

def update_foods():
    # Nutrition-focused and Ayurvedic food items data
    nutrition_foods = [
        # Grains
        {
            'name': 'Quinoa',
            'name_sanskrit': '–',
            'food_group': 'grains',
            'vata_effect': 1, 'pitta_effect': 0, 'kapha_effect': 2,
            'primary_taste': 'sweet', 'secondary_taste': 'astringent',
            'energy': 'heating', 'digestibility': 'easy',
            'description': 'A nutrient-dense seed-like grain rich in protein and fiber.',
            'health_benefits': 'Complete protein, high in magnesium and iron. Excellent for building strength (Ojas).'
        },
        {
            'name': 'Amaranth',
            'name_sanskrit': 'Rajgira',
            'food_group': 'grains',
            'vata_effect': 1, 'pitta_effect': 0, 'kapha_effect': 1,
            'primary_taste': 'sweet', 'secondary_taste': 'astringent',
            'energy': 'heating', 'digestibility': 'easy',
            'description': 'An ancient grain high in calcium and vital amino acids.',
            'health_benefits': 'Promotes bone health, easily digestible protein source.'
        },
        # Legumes
        {
            'name': 'Black Beans',
            'name_sanskrit': '–',
            'food_group': 'legumes',
            'vata_effect': -1, 'pitta_effect': 1, 'kapha_effect': 1,
            'primary_taste': 'astringent', 'energy': 'cooling', 'digestibility': 'heavy',
            'description': 'Fiber-rich beans that support heart health and steady energy.',
            'health_benefits': 'High in antioxidants and protein. Best when spiced to prevent gas.'
        },
        # Fruits
        {
            'name': 'Blueberries',
            'name_sanskrit': '–',
            'food_group': 'fruits',
            'vata_effect': 0, 'pitta_effect': 1, 'kapha_effect': 1,
            'primary_taste': 'sweet', 'secondary_taste': 'sour',
            'energy': 'cooling', 'digestibility': 'easy',
            'description': 'Superfood berries packed with vitamins and antioxidants.',
            'health_benefits': 'Cognitive support, anti-inflammatory, and immune boosting.'
        },
        # Vegetables
        {
            'name': 'Kale',
            'name_sanskrit': '–',
            'food_group': 'vegetables',
            'vata_effect': -1, 'pitta_effect': 1, 'kapha_effect': 1,
            'primary_taste': 'bitter', 'secondary_taste': 'astringent',
            'energy': 'cooling', 'digestibility': 'heavy',
            'description': 'Leafy green powerhouse rich in vitamins A, K, and C.',
            'health_benefits': 'Detoxifying, supports blood health and contains high calcium.'
        },
        {
            'name': 'Beetroot',
            'name_sanskrit': 'Palakya-vishesha',
            'food_group': 'vegetables',
            'vata_effect': 1, 'pitta_effect': -1, 'kapha_effect': -1,
            'primary_taste': 'sweet', 'secondary_taste': 'earthy',
            'energy': 'heating', 'digestibility': 'moderate',
            'description': 'Root vegetable that supports liver health and blood circulation.',
            'health_benefits': 'Purifies blood, high in iron and folate. Improves stamina.'
        }
    ]

    for data in nutrition_foods:
        food, created = Food.objects.update_or_create(
            name=data['name'],
            defaults=data
        )
        if created:
            print(f"Created nutrient-dense food: {food.name}")
        else:
            print(f"Updated food with nutritional facts: {food.name}")

if __name__ == "__main__":
    update_foods()
