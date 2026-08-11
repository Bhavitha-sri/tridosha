
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from diet_recommendations.models import Food
from recipes.models import Recipe, RecipeTag
from seasonal_guidance.models import SeasonalGuidance, DailyRoutine
from shopping.models import PantryStaple
from datetime import timedelta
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
            'end_date': timezone.now().date() + timedelta(days=7)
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

def populate_pantry_staples():
    print("Populating Pantry Staples...")
    
    # Clear existing staples
    PantryStaple.objects.all().delete()
    
    # Vata Staples
    vata_staples = [
        ('Rice', 'grains', 'Grounding and nourishing for Vata dosha', 1,
         'Use in daily meals. Basmati rice is especially recommended.'),
        ('Sesame Oil', 'oils', 'Warming and grounding oil for Vata', 1,
         'Use for cooking and oil massage (abhyanga).'),
        ('Ghee', 'oils', 'Most balancing fat for Vata constitution', 1,
         'Use liberally in cooking and food preparation.'),
        ('Mung Beans', 'legumes', 'Easy to digest protein for Vata', 1,
         'Cook well and serve with spices. Ideal for kitchari.'),
        ('Ginger', 'spices', 'Stimulates digestion for Vata types', 2,
         'Use fresh ginger in cooking and tea.'),
        ('Cumin', 'spices', 'Enhances digestion without aggravating Vata', 2,
         'Add to curries and dal dishes.'),
        ('Turmeric', 'spices', 'Anti-inflammatory, warming for Vata', 2,
         'Use in daily cooking and golden milk.'),
        ('Milks & Yogurt', 'dairy', 'Nourishing and building for Vata', 1,
         'Take warm with ghee and spices.'),
        ('Almonds', 'nuts_seeds', 'Nutritive and grounding for Vata', 2,
         'Soak overnight, peel and eat, or use in milk.'),
        ('Dates', 'sweeteners', 'Sweet and building for Vata', 2,
         'Use as natural sweetener in warm milk.'),
        ('Warm Herbal Teas', 'beverages', 'Soothing and stabilizing', 2,
         'Ginger, tulsi, and chamomile teas are excellent.'),
    ]

    for name, category, description, priority, usage in vata_staples:
        PantryStaple.objects.create(
            dosha='vata',
            item_name=name,
            category=category,
            description=description,
            priority=priority,
            usage_tips=usage
        )

    # Pitta Staples
    pitta_staples = [
        ('Coconut Oil', 'oils', 'Cooling and soothing for Pitta', 1,
         'Best oil for Pitta. Use for cooking and oil massage.'),
        ('Ghee', 'oils', 'Cooling ghee supports Pitta health', 1,
         'Less than Vata but still beneficial when used mindfully.'),
        ('Barley', 'grains', 'Cooling grain for Pitta constitution', 2,
         'Use in place of rice sometimes for variety.'),
        ('Basmati Rice', 'grains', 'Cooling and easy to digest for Pitta', 1,
         'Best rice choice for Pitta type individuals.'),
        ('Mung Beans', 'legumes', 'Cooling and light protein for Pitta', 1,
         'Perfect for Pitta digestion. Cook with cooling spices.'),
        ('Cilantro', 'spices', 'Cooling herb that aids Pitta digestion', 2,
         'Add fresh to salads, curries, and chutneys.'),
        ('Fennel Seeds', 'spices', 'Cooling and soothing for Pitta', 2,
         'Chew after meals or brew as tea.'),
        ('Cardamom', 'spices', 'Cooling aromatic for Pitta', 2,
         'Add to tea, desserts, and rice dishes.'),
        ('Coconut', 'nuts_seeds', 'Very cooling, nourishing for Pitta', 1,
         'Fresh coconut, coconut water, and shredded coconut.'),
        ('Milk & Lassi', 'dairy', 'Cooling dairy for Pitta', 1,
         'Take cool but not iced. Yogurt lassi is ideal.'),
        ('Pomegranate', 'fruits', 'Cooling and cleansing for Pitta', 2,
         'Pomegranate juice is excellent for Pitta.'),
        ('Cooling Herbal Teas', 'beverages', 'Soothing for heated Pitta', 2,
         'Hibiscus, mint, and rose petal teas are cooling.'),
    ]

    for name, category, description, priority, usage in pitta_staples:
        PantryStaple.objects.create(
            dosha='pitta',
            item_name=name,
            category=category,
            description=description,
            priority=priority,
            usage_tips=usage
        )

    # Kapha Staples
    kapha_staples = [
        ('Mustard Oil', 'oils', 'Stimulating and warming for Kapha', 1,
         'Use for cooking and dry massage (garshana).'),
        ('Sesame Oil', 'oils', 'Warming and stimulating for Kapha', 2,
         'Use for self-massage to stimulate circulation.'),
        ('Millet', 'grains', 'Light and drying for Kapha', 1,
         'Best grain choice for Kapha constitution.'),
        ('Quinoa', 'grains', 'Light protein grain for Kapha', 2,
         'Easy to prepare and energizing.'),
        ('Chickpeas', 'legumes', 'Stimulating and light for Kapha', 1,
         'Cook well-spiced to aid digestion.'),
        ('Black Beans', 'legumes', 'Drying and light for Kapha', 2,
         'Excellent for grounding Kapha energy.'),
        ('Chili Peppers', 'spices', 'Stimulating and warming for Kapha', 2,
         'Add heat to meals to boost metabolism.'),
        ('Black Pepper', 'spices', 'Stimulating and warming for Kapha', 1,
         'Add to every meal to enhance digestion.'),
        ('Ginger', 'spices', 'Warming and stimulating for Kapha', 1,
         'Fresh ginger is essential for Kapha.'),
        ('Dry Herbs', 'spices', 'Stimulating and warming properties', 2,
         'Oregano, thyme, and other dry herbs support Kapha.'),
        ('Seeds', 'nuts_seeds', 'Light and stimulating for Kapha', 2,
         'Sunflower and pumpkin seeds are ideal.'),
        ('Warm Spiced Teas', 'beverages', 'Stimulating for sluggish Kapha', 2,
         'Ginger, cardamom, and cinnamon teas.'),
    ]

    for name, category, description, priority, usage in kapha_staples:
        PantryStaple.objects.create(
            dosha='kapha',
            item_name=name,
            category=category,
            description=description,
            priority=priority,
            usage_tips=usage
        )

    # General Staples (for all doshas)
    general_staples = [
        ('Turmeric', 'spices', 'Universal healing spice with anti-inflammatory properties', 1,
         'Used in Ayurveda for centuries. Add to daily meals and golden milk.'),
        ('Rock Salt', 'spices', 'Better than table salt, used in Ayurvedic cooking', 1,
         'Use instead of refined table salt in all dishes.'),
        ('Flax Seeds', 'nuts_seeds', 'Healthy omega-3 fats for all doshas', 2,
         'Soak overnight or grind fresh. Add to smoothies.'),
        ('Honey', 'sweeteners', 'Beneficial for all, especially Kapha when used raw', 2,
         'Add to tea after it cools. Never heat honey.'),
        ('Filtered Water', 'beverages', 'Foundation of Ayurvedic hydration', 1,
         'Boil water and let it cool for optimal health.'),
    ]

    for name, category, description, priority, usage in general_staples:
        PantryStaple.objects.create(
            dosha='general',
            item_name=name,
            category=category,
            description=description,
            priority=priority,
            usage_tips=usage
        )
    
    print("Pantry staples populated successfully!")

def generate_recipe_images_auto():
    """Automatically generate images for recipes without images"""
    print("Generating recipe images...")
    import subprocess
    result = subprocess.run(['python', 'manage.py', 'generate_recipe_images'], 
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("Recipe images generated successfully!")
    else:
        print("Note: Recipe images can be generated using: python manage.py generate_recipe_images")

if __name__ == '__main__':
    populate_foods()
    populate_recipes()
    populate_seasons()
    populate_routines()
    populate_meal_plans()
    populate_pantry_staples()
    generate_recipe_images_auto()
    print("Database population complete!")
