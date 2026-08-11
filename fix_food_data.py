import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from diet_recommendations.models import Food

def fix_food_data():
    # Correct Ayurvedic principles for main foods
    # 2 = Strongly Balances/Pacifies, 1 = Balances, 0 = Neutral, -1 = Aggravates, -2 = Strongly Aggravates
    corrections = [
        {'name': 'Ghee', 'v': 2, 'p': 2, 'k': -1}, # Ghee pacifies V/P, increases K in excess
        {'name': 'Mung Dal', 'v': 1, 'p': 2, 'k': 2}, # Tridoshic, especially good for P/K
        {'name': 'Basmati Rice', 'v': 1, 'p': 1, 'k': -1}, # Good for V/P, slightly heavy for K
        {'name': 'Honey (raw)', 'v': 1, 'p': -1, 'k': 2}, # Warms V, heats P, clears K
        {'name': 'Ginger', 'v': 2, 'p': -1, 'k': 2}, # Great for V/K, can be too hot for P
        {'name': 'Turmeric', 'v': 1, 'p': 1, 'k': 2}, # Tridoshic, excellent for K
        {'name': 'Spinach', 'v': -1, 'p': 1, 'k': 1}, # Can aggravate V, good for P/K
        {'name': 'Cucumber', 'v': -1, 'p': 2, 'k': -1}, # Cooling for P, but can be too cold/wet for V/K
        {'name': 'Apple (Sweet)', 'v': 1, 'p': 2, 'k': 0}, # Sweet apples balance V/P
        {'name': 'Banana', 'v': 2, 'p': -1, 'k': -2}, # Good for V, too heavy/sweet for P/K
        {'name': 'Coconut Oil', 'v': 1, 'p': 2, 'k': -1}, # Good for V/P, heavy for K
        {'name': 'Oats', 'v': 2, 'p': 1, 'k': -1}, # Grounding for V, good for P, heavy for K
    ]

    for item in corrections:
        food = Food.objects.filter(name=item['name']).first()
        if food:
            food.vata_effect = item['v']
            food.pitta_effect = item['p']
            food.kapha_effect = item['k']
            food.save()
            print(f"Corrected: {food.name}")
        else:
            print(f"Not found: {item['name']}")

if __name__ == "__main__":
    fix_food_data()
