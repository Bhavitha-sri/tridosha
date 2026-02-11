
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from diet_recommendations.models import Food
from recipes.models import Recipe, RecipeTag
from seasonal_guidance.models import SeasonalGuidance, DailyRoutine
from django.utils import timezone

def populate_foods():
    print("Populating Foods...")
    foods = [
        # Grains
        {'name': 'Basmati Rice', 'group': 'grains', 'vata': 0, 'pitta': 1, 'kapha': 1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Oats', 'group': 'grains', 'vata': 1, 'pitta': 1, 'kapha': -1, 'taste': 'sweet', 'energy': 'neutral'},
        {'name': 'Quinoa', 'group': 'grains', 'vata': -1, 'pitta': 1, 'kapha': 1, 'taste': 'astringent', 'energy': 'heating'},
        {'name': 'Red Rice', 'group': 'grains', 'vata': 1, 'pitta': 1, 'kapha': 0, 'taste': 'sweet', 'energy': 'cooling'},
        
        # Vegetables
        {'name': 'Spinach', 'group': 'vegetables', 'vata': -1, 'pitta': -1, 'kapha': 1, 'taste': 'bitter', 'energy': 'cooling'},
        {'name': 'Carrots', 'group': 'vegetables', 'vata': 1, 'pitta': 1, 'kapha': 0, 'taste': 'sweet', 'energy': 'heating'},
        {'name': 'Sweet Potato', 'group': 'vegetables', 'vata': 1, 'pitta': 1, 'kapha': -1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Cucumber', 'group': 'vegetables', 'vata': 0, 'pitta': 1, 'kapha': -1, 'taste': 'sweet', 'energy': 'cooling'},
        
        # Fruits
        {'name': 'Apple (Sweet)', 'group': 'fruits', 'vata': 1, 'pitta': 1, 'kapha': -1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Banana', 'group': 'fruits', 'vata': 1, 'pitta': 0, 'kapha': -1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Pomegranate', 'group': 'fruits', 'vata': 1, 'pitta': 1, 'kapha': 1, 'taste': 'astringent', 'energy': 'cooling'},
        {'name': 'Coconut', 'group': 'fruits', 'vata': 1, 'pitta': 1, 'kapha': 0, 'taste': 'sweet', 'energy': 'cooling'},
        
        # Legumes
        {'name': 'Mung Dal', 'group': 'legumes', 'vata': 1, 'pitta': 1, 'kapha': 1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Red Lentils', 'group': 'legumes', 'vata': -1, 'pitta': 1, 'kapha': 1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Chickpeas', 'group': 'legumes', 'vata': -1, 'pitta': -1, 'kapha': 1, 'taste': 'astringent', 'energy': 'cooling'},
        
        # Spices
        {'name': 'Ginger', 'group': 'spices', 'vata': 1, 'pitta': -1, 'kapha': 1, 'taste': 'pungent', 'energy': 'heating'},
        {'name': 'Turmeric', 'group': 'spices', 'vata': 1, 'pitta': 1, 'kapha': 1, 'taste': 'bitter', 'energy': 'heating'},
        {'name': 'Cumin', 'group': 'spices', 'vata': 1, 'pitta': 1, 'kapha': 1, 'taste': 'pungent', 'energy': 'heating'},
        {'name': 'Cardamom', 'group': 'spices', 'vata': 1, 'pitta': 1, 'kapha': 1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Fennel', 'group': 'spices', 'vata': 1, 'pitta': 1, 'kapha': 1, 'taste': 'sweet', 'energy': 'cooling'},
        {'name': 'Cilantro', 'group': 'spices', 'vata': -1, 'pitta': 1, 'kapha': 1, 'taste': 'bitter', 'energy': 'cooling'},
    ]
    
    for f in foods:
        Food.objects.get_or_create(
            name=f['name'],
            defaults={
                'food_group': f['group'],
                'vata_effect': f['vata'],
                'pitta_effect': f['pitta'],
                'kapha_effect': f['kapha'],
                'primary_taste': f['taste'],
                'energy': f['energy']
            }
        )

def populate_recipes():
    print("Populating Recipes...")
    # Tags
    tag_bf, _ = RecipeTag.objects.get_or_create(name='Breakfast', tag_type='meal')
    tag_ln, _ = RecipeTag.objects.get_or_create(name='Lunch', tag_type='meal')
    tag_dn, _ = RecipeTag.objects.get_or_create(name='Dinner', tag_type='meal')
    tag_snack, _ = RecipeTag.objects.get_or_create(name='Snack', tag_type='meal')
    tag_tridoshic, _ = RecipeTag.objects.get_or_create(name='Tridoshic', tag_type='dosha')
    tag_vata, _ = RecipeTag.objects.get_or_create(name='Vata Balancing', tag_type='dosha')
    tag_pitta, _ = RecipeTag.objects.get_or_create(name='Pitta Balancing', tag_type='dosha')
    
    # Recipes
    kitchari, created = Recipe.objects.get_or_create(
        name='Tridoshic Kitchari',
        defaults={
            'description': 'A healing blend of rice and mung dal, perfect for detox.',
            'prep_time_minutes': 10,
            'cook_time_minutes': 30,
            'servings': 4,
            'ingredients': '1 cup Basmati Rice\n1/2 cup Mung Dal\n1 tsp Turmeric\n1 tsp Cumin\n1 inch Ginger\n2 tbsp Ghee\n4 cups Water',
            'instructions': '1. Wash rice and dal.\n2. Heat ghee, add spices.\n3. Add rice/dal and water.\n4. Simmer until soft.',
            'vata_effect': 'balances',
            'pitta_effect': 'balances',
            'kapha_effect': 'balances',
            'meal_type': 'lunch',
            'digestibility': 'easy'
        }
    )
    if created:
        kitchari.tags.add(tag_ln, tag_dn, tag_tridoshic)
        
    oatmeal, created = Recipe.objects.get_or_create(
        name='Spiced Oatmeal',
        defaults={
            'description': 'Warm and grounding oatmeal with cinnamon and apples.',
            'prep_time_minutes': 5,
            'cook_time_minutes': 10,
            'servings': 1,
            'ingredients': '1/2 cup Oats\n1 cup Water\n1 Apple (Sweet)\n1 tsp Cinnamon',
            'instructions': '1. Cook oats in water.\n2. Add chopped apple and cinnamon.\n3. Serve warm.',
            'vata_effect': 'balances',
            'pitta_effect': 'balances',
            'kapha_effect': 'increases',
            'meal_type': 'breakfast',
            'digestibility': 'moderate'
        }
    )
    if created:
        oatmeal.tags.add(tag_bf, tag_vata)

    # Add Roasted Sweet Potato
    potato, created = Recipe.objects.get_or_create(
        name='Baked Sweet Potato with Ghee',
        defaults={
            'description': 'A grounding and nourishing dish for Vata.',
            'prep_time_minutes': 5,
            'cook_time_minutes': 45,
            'servings': 1,
            'ingredients': '1 large Sweet Potato\n2 tbsp Ghee\n1/2 tsp Cumin\n1/2 tsp Salt',
            'instructions': '1. Poke holes in sweet potato.\n2. Bake at 400F for 45 mins.\n3. Slice open and top with ghee and spices.',
            'vata_effect': 'balances',
            'pitta_effect': 'balances',
            'kapha_effect': 'increases',
            'meal_type': 'dinner',
            'digestibility': 'moderate',
            'ayurvedic_notes': 'Sweet potato is very grounding for Vata but should be eaten with spices.'
        }
    )
    if created:
        potato.tags.add(tag_dn, tag_vata)

    # Add Red Lentil Soup
    lentils, created = Recipe.objects.get_or_create(
        name='Golden Red Lentil Soup',
        defaults={
            'description': 'A protein-rich, nourishing soup for Pitta and Vata.',
            'prep_time_minutes': 10,
            'cook_time_minutes': 25,
            'servings': 3,
            'ingredients': '1 cup Red Lentils\n4 cups Water\n1 tsp Turmeric\n1 tsp Coriander powder\n1 tbsp Coconut oil',
            'instructions': '1. Rinse lentils.\n2. Boil with turmeric and water until soft.\n3. Tempered with oil and coriander.',
            'vata_effect': 'balances',
            'pitta_effect': 'balances',
            'kapha_effect': 'neutral',
            'meal_type': 'lunch',
            'digestibility': 'easy'
        }
    )
    if created:
        lentils.tags.add(tag_ln, tag_pitta)

def populate_seasons():
    print("Populating Seasons...")
    seasons = [
        ('spring', 'Spring (Vasant)', 'kapha', 'Bitter, Pungent, Astringent', 'Sweet, Sour, Salty', 
         'Liquefies accumulated Kapha. Focus on light, warming, and easy-to-digest foods.',
         'Ginger tea, Barley, Honey, Leafy greens', 'Ice cream, Cold drinks, Deep fried foods'),
        ('summer', 'Summer (Grishma)', 'pitta', 'Sweet, Bitter, Astringent', 'Pungent, Sour, Salty', 
         'Pitta is high. Stay cool. Favor juicy fruits and cooling herbs.',
         'Watermelon, Cucumber, Mint, Cilantro, Coconut', 'Chili, Garlic, Coffee, Alcohol'),
        ('monsoon', 'Monsoon (Varsha)', 'vata', 'Sweet, Sour, Salty', 'Bitter, Pungent, Astringent', 
         'Vata is aggravated. Agni (digestion) is weak. Eat light, warm, freshly cooked meals.',
         'Grains, Soups, Ghee, Ginger', 'Raw salad, Sprouted beans, Cold food'),
        ('autumn', 'Autumn (Sharad)', 'pitta', 'Sweet, Bitter, Astringent', 'Salty, Sour, Pungent', 
         'Pitta is high. Cleanse blood with bitter greens and cooling fats.',
         'Ghee, Milk, Pomegranate, Basmati Rice', 'Fermented foods, Yogurt, Vinegar'),
        ('early_winter', 'Early Winter (Hemant)', 'vata', 'Sweet, Sour, Salty', 'Bitter, Astringent', 
         'Appetite is strongest. Eat nourishing, heavy foods to sustain energy.',
         'Nuts, Seeds, Root vegetables, Oils', 'Light salads, Dry crackers'),
        ('late_winter', 'Late Winter (Shishir)', 'kapha', 'Pungent, Bitter, Astringent', 'Sweet, Sour', 
         'Accumulates Kapha. Keep warm and active. Move toward lighter spring foods.',
         'Spicy tea, Grains, Steamed veggies', 'heavy dairy, sugar'),
    ]
    
    for code, name, dosha, favor, avoid, desc, foods_fav, foods_avo in seasons:
        SeasonalGuidance.objects.get_or_create(
            season=code,
            defaults={
                'dominant_dosha': dosha,
                'description': desc,
                'foods_to_favor': foods_fav,
                'foods_to_avoid': foods_avo,
                'recommended_tastes': favor,
                'tastes_to_reduce': avoid,
                'hydration_tips': 'Drink warm water with ginger.' if dosha != 'pitta' else 'Sip room temperature water with mint.',
                'recommended_spices': 'Turmeric, Ginger, Cumin' if dosha != 'pitta' else 'Coriander, Fennel, Cardamom',
                'common_imbalances': f'{dosha.title()} aggravation, sluggishness or inflammation.'
            }
        )

def populate_routines():
    print("Populating Daily Routines...")
    routines = [
        ('vata', '06:00 AM', 'Oil pulling, warm water', 'Yoga (slow)', '07:30 AM', '12:30 PM', '06:00 PM', '10:00 PM'),
        ('pitta', '05:30 AM', 'Cool water splash', 'Swimming/Yoga', '07:00 AM', '12:00 PM', '06:30 PM', '10:30 PM'),
        ('kapha', '05:00 AM', 'Dry brushing', 'Vigorous Cardio', '08:00 AM', '01:00 PM', '07:00 PM', '11:00 PM'),
    ]
    
    for dosha, wake, ritual, exercise, bf, ln, dn, sleep in routines:
        DailyRoutine.objects.get_or_create(
            dosha=dosha,
            defaults={
                'wake_time_recommendation': wake,
                'morning_rituals': ritual,
                'morning_exercise': exercise,
                'breakfast_time': bf,
                'breakfast_description': 'Warm and grounding' if dosha == 'vata' else 'Light' if dosha == 'kapha' else 'Substantial',
                'lunch_time': ln,
                'lunch_description': 'Largest meal of the day',
                'dinner_time': dn,
                'dinner_description': 'Light and easy to digest',
                'sleep_time_recommendation': sleep,
                'water_drinking_times': 'Sip warm water throughout the day.',
                'eating_pace_tips': 'Eat in a calm environment.',
                'evening_activities': 'Read or meditate.',
            }
        )

def populate_meal_plans():
    print("Populating Meal Plans...")
    from meal_plans.models import MealPlan, MealSlot
    from recipes.models import Recipe
    from django.contrib.auth.models import User
    
    # Ensure we have a user to attach to
    user = User.objects.first()
    if not user:
        print("No users found. Skipping Meal Plan creation. Create a superuser first!")
        return
        
    # Get recipes
    kitchari = Recipe.objects.filter(name__contains='Kitchari').first()
    oatmeal = Recipe.objects.filter(name__contains='Oatmeal').first()
    
    if not kitchari or not oatmeal:
        print("Recipes missing. Skipping Meal Plan.")
        return

    # Create a Plan
    plan, created = MealPlan.objects.get_or_create(
        user=user,
        name='Detox Week',
        defaults={
            'notes': 'A simple kitchari cleanse.',
            'start_date': timezone.now().date(),
            'end_date': timezone.now().date() + timezone.timedelta(days=7)
        }
    )
    
    if created:
        # Add slots for Day 1
        day1 = plan.start_date
        
        MealSlot.objects.create(
            meal_plan=plan,
            date=day1,
            meal_type='breakfast',
            recipe=oatmeal,
            servings=1
        )
        MealSlot.objects.create(
            meal_plan=plan,
            date=day1,
            meal_type='lunch',
            recipe=kitchari,
            servings=2
        )
        MealSlot.objects.create(
            meal_plan=plan,
            date=day1,
            meal_type='dinner',
            recipe=kitchari,
            servings=2
        )

if __name__ == '__main__':
    populate_foods()
    populate_recipes()
    populate_seasons()
    populate_routines()
    populate_meal_plans()
    print("Database population complete!")
