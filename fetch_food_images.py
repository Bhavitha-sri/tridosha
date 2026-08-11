"""
Enhanced Food Image Fetcher for Tridosha
Fetches high-quality images for Ayurvedic foods and recipes
"""
import os
import django
import requests
from django.core.files.base import ContentFile
import time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from diet_recommendations.models import Food
from recipes.models import Recipe

# Comprehensive Ayurvedic Food Image Mapping
# Using high-quality images from Pexels and Unsplash
FOOD_IMAGE_MAP = {
    # GRAINS & CEREALS
    'Basmati Rice': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'Brown Rice': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'White Rice': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'Quinoa': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'Oats': 'https://images.unsplash.com/photo-1517673132405-a56a62b18caf?w=400',
    'Barley': 'https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400',
    'Millet': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'Amaranth': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'Buckwheat': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400',
    'Wheat': 'https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400',
    
    # LEGUMES & PULSES
    'Mung Dal': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Mung Beans': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Red Lentils': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Yellow Lentils': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Chickpeas': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Black Beans': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Kidney Beans': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Split Peas': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Urad Dal': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Toor Dal': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    
    # VEGETABLES
    'Spinach': 'https://images.unsplash.com/photo-1576045057995-568f588f82fb?w=400',
    'Kale': 'https://images.unsplash.com/photo-1574316071802-0d684efa7bf5?w=400',
    'Carrots': 'https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=400',
    'Beetroot': 'https://images.unsplash.com/photo-1615485500704-8e990f9900f7?w=400',
    'Sweet Potato': 'https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=400',
    'Pumpkin': 'https://images.unsplash.com/photo-1569976710208-b52636b52c09?w=400',
    'Cucumber': 'https://images.unsplash.com/photo-1604977042946-1eecc30f269e?w=400',
    'Zucchini': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    'Tomato': 'https://images.unsplash.com/photo-1592924357228-91a4daadcfea?w=400',
    'Bell Pepper': 'https://images.unsplash.com/photo-1563565375-f3fdfdbefa83?w=400',
    'Broccoli': 'https://images.unsplash.com/photo-1584270354949-c26b0d5b4a0c?w=400',
    'Cauliflower': 'https://images.unsplash.com/photo-1568584711271-e0a5f7c0e4a1?w=400',
    'Asparagus': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    'Green Beans': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    'Okra': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    'Eggplant': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    'Radish': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    'Cabbage': 'https://images.unsplash.com/photo-1597362925123-77861d3fbac7?w=400',
    
    # FRUITS
    'Apple': 'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400',
    'Apple (Sweet)': 'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400',
    'Banana': 'https://images.unsplash.com/photo-1603833665858-e61d17a86224?w=400',
    'Mango': 'https://images.unsplash.com/photo-1553279768-865429fa0078?w=400',
    'Papaya': 'https://images.unsplash.com/photo-1517282009859-f000ec3b26fe?w=400',
    'Pomegranate': 'https://images.unsplash.com/photo-1615485500704-8e990f9900f7?w=400',
    'Orange': 'https://images.unsplash.com/photo-1547514701-42782101795e?w=400',
    'Grapes': 'https://images.unsplash.com/photo-1599819177795-e6c4c6d0e171?w=400',
    'Pear': 'https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=400',
    'Peach': 'https://images.unsplash.com/photo-1629828874514-d05e24a4f1f1?w=400',
    'Plum': 'https://images.unsplash.com/photo-1629828874514-d05e24a4f1f1?w=400',
    'Berries': 'https://images.unsplash.com/photo-1498557850523-fd3d118b962e?w=400',
    'Blueberries': 'https://images.unsplash.com/photo-1498557850523-fd3d118b962e?w=400',
    'Strawberries': 'https://images.unsplash.com/photo-1464965911861-746a04b4bca6?w=400',
    'Watermelon': 'https://images.unsplash.com/photo-1587049352846-4a222e784720?w=400',
    'Coconut': 'https://images.unsplash.com/photo-1598511757337-fe2cafc31ba0?w=400',
    'Dates': 'https://images.unsplash.com/photo-1587049352846-4a222e784720?w=400',
    'Figs': 'https://images.unsplash.com/photo-1587049352846-4a222e784720?w=400',
    
    # DAIRY
    'Milk': 'https://images.unsplash.com/photo-1550583724-b2692b85b150?w=400',
    'Yogurt': 'https://images.unsplash.com/photo-1488477181946-6428a0291777?w=400',
    'Ghee': 'https://images.unsplash.com/photo-1628088062854-d1870b4553da?w=400',
    'Butter': 'https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=400',
    'Paneer': 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400',
    'Cheese': 'https://images.unsplash.com/photo-1486297678162-eb2a19b0a32d?w=400',
    
    # NUTS & SEEDS
    'Almonds': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Walnuts': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Cashews': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Pistachios': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Pumpkin Seeds': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Sunflower Seeds': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Sesame Seeds': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Flax Seeds': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    'Chia Seeds': 'https://images.unsplash.com/photo-1508747703725-719777637510?w=400',
    
    # OILS & FATS
    'Coconut Oil': 'https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400',
    'Olive Oil': 'https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400',
    'Sesame Oil': 'https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400',
    'Mustard Oil': 'https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400',
    
    # SPICES & HERBS
    'Turmeric': 'https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400',
    'Ginger': 'https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400',
    'Cumin': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Coriander': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Cardamom': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Cinnamon': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Black Pepper': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Cloves': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Fennel': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Fenugreek': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=400',
    'Mint': 'https://images.unsplash.com/photo-1628556270448-4d4e4148e1b1?w=400',
    'Basil': 'https://images.unsplash.com/photo-1628556270448-4d4e4148e1b1?w=400',
    'Cilantro': 'https://images.unsplash.com/photo-1628556270448-4d4e4148e1b1?w=400',
    
    # SWEETENERS
    'Honey': 'https://images.unsplash.com/photo-1587049352846-4a222e784720?w=400',
    'Jaggery': 'https://images.unsplash.com/photo-1587049352846-4a222e784720?w=400',
    'Maple Syrup': 'https://images.unsplash.com/photo-1587049352846-4a222e784720?w=400',
    
    # BEVERAGES
    'Green Tea': 'https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400',
    'Herbal Tea': 'https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400',
    'Ginger Tea': 'https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400',
    
    # RECIPES - Specific Ayurvedic Dishes
    'Warm Amaranth Porridge': 'https://images.unsplash.com/photo-1511690656952-34342bb7c2f2?w=800',
    'Roasted Beetroot and Spinach Salad': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=800',
    'Quinoa and Kale Power Bowl': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800',
    'Golden Red Lentil Soup': 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=800',
    'Baked Sweet Potato with Ghee': 'https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=800',
    'Cooling Cucumber Salad': 'https://images.unsplash.com/photo-1621506289937-a8e4df240d0b?w=800',
    'Spiced Oatmeal': 'https://images.unsplash.com/photo-1494390248081-4e521a5940db?w=800',
    'Tridoshic Kitchari': 'https://images.unsplash.com/photo-1626082927389-6cd937cdc507?w=800',
    'Classic Kitchari': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=800',
    'Red Lentil Soup with Bitter Greens': 'https://images.unsplash.com/photo-1616428782352-78d227f4ff68?w=800',
    'Spicy Chickpea and Kale Stir-fry': 'https://images.unsplash.com/photo-1511690078446-f0bbac2a7fad?w=800',
    'Baked Apple with Spices': 'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=800',
    'Steamed Basmati with Cooling Greens': 'https://images.unsplash.com/photo-1586201375761-83865001e31c?w=800',
    'Mung Bean Salad with Cucumber': 'https://images.unsplash.com/photo-1604977042946-1eecc30f269e?w=800',
    'Coconut and Berry Smoothie Bowl': 'https://images.unsplash.com/photo-1590301157890-4810ed352733?w=800',
    'Butternut Squash Risotto (Ayurvedic)': 'https://images.unsplash.com/photo-1476124369491-e7addf5db371?w=800',
    'Sweet Potato and Mung Dal Soup': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?w=800',
    'Warm Spiced Oatmeal': 'https://images.unsplash.com/photo-1517673132405-a56a62b18caf?w=800',
    'Mung Dal Khichdi': 'https://images.unsplash.com/photo-1505253716362-afaba1ad3965?w=800',
    'Golden Turmeric Latte': 'https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=800',
}


def fetch_images(delay=1.0, max_retries=3):
    """
    Fetch images for foods and recipes
    
    Args:
        delay: Delay between requests in seconds (to be respectful to servers)
        max_retries: Maximum number of retries for failed downloads
    """
    print("=" * 60)
    print("TRIDOSHA FOOD IMAGE FETCHER")
    print("=" * 60)
    print(f"Total images in map: {len(FOOD_IMAGE_MAP)}")
    print()
    
    # Statistics
    stats = {
        'food_success': 0,
        'food_failed': 0,
        'food_skipped': 0,
        'recipe_success': 0,
        'recipe_failed': 0,
        'recipe_skipped': 0,
    }
    
    # Process Foods
    print("\n" + "=" * 60)
    print("PROCESSING FOODS")
    print("=" * 60)
    foods = Food.objects.filter(image='')
    print(f"Found {foods.count()} foods without images\n")
    
    for food in foods:
        if food.name in FOOD_IMAGE_MAP:
            url = FOOD_IMAGE_MAP[food.name]
            print(f"[FETCH]Fetching: {food.name}")
            print(f"   URL: {url[:60]}...")
            
            success = False
            for attempt in range(max_retries):
                try:
                    response = requests.get(url, timeout=15)
                    if response.status_code == 200:
                        filename = f"{food.name.replace(' ', '_').replace('(', '').replace(')', '')}.jpg"
                        food.image.save(filename, ContentFile(response.content), save=True)
                        print(f"   [OK]SUCCESS - Saved as {filename}")
                        stats['food_success'] += 1
                        success = True
                        break
                    else:
                        print(f"   [WARN] Attempt {attempt + 1}: Status {response.status_code}")
                except Exception as e:
                    print(f"   [WARN] Attempt {attempt + 1}: {str(e)[:50]}")
                
                if attempt < max_retries - 1:
                    time.sleep(delay)
            
            if not success:
                print(f"   [FAIL]FAILED after {max_retries} attempts")
                stats['food_failed'] += 1
            
            # Respectful delay between requests
            time.sleep(delay)
        else:
            print(f"[SKIP] Skipped: {food.name} (not in image map)")
            stats['food_skipped'] += 1
    
    # Process Recipes
    print("\n" + "=" * 60)
    print("PROCESSING RECIPES")
    print("=" * 60)
    recipes = Recipe.objects.filter(image='')
    print(f"Found {recipes.count()} recipes without images\n")
    
    for recipe in recipes:
        if recipe.name in FOOD_IMAGE_MAP:
            url = FOOD_IMAGE_MAP[recipe.name]
            print(f"[FETCH]Fetching: {recipe.name}")
            print(f"   URL: {url[:60]}...")
            
            success = False
            for attempt in range(max_retries):
                try:
                    response = requests.get(url, timeout=15)
                    if response.status_code == 200:
                        filename = f"recipe_{recipe.name.replace(' ', '_')}.jpg"
                        recipe.image.save(filename, ContentFile(response.content), save=True)
                        print(f"   [OK]SUCCESS - Saved as {filename}")
                        stats['recipe_success'] += 1
                        success = True
                        break
                    else:
                        print(f"   [WARN] Attempt {attempt + 1}: Status {response.status_code}")
                except Exception as e:
                    print(f"   [WARN] Attempt {attempt + 1}: {str(e)[:50]}")
                
                if attempt < max_retries - 1:
                    time.sleep(delay)
            
            if not success:
                print(f"   [FAIL]FAILED after {max_retries} attempts")
                stats['recipe_failed'] += 1
            
            # Respectful delay between requests
            time.sleep(delay)
        else:
            print(f"[SKIP] Skipped: {recipe.name} (not in image map)")
            stats['recipe_skipped'] += 1
    
    # Print Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"\n[STATS]FOODS:")
    print(f"   [OK]Success: {stats['food_success']}")
    print(f"   [FAIL]Failed:  {stats['food_failed']}")
    print(f"   [SKIP] Skipped: {stats['food_skipped']}")
    
    print(f"\n[STATS]RECIPES:")
    print(f"   [OK]Success: {stats['recipe_success']}")
    print(f"   [FAIL]Failed:  {stats['recipe_failed']}")
    print(f"   [SKIP] Skipped: {stats['recipe_skipped']}")
    
    total_success = stats['food_success'] + stats['recipe_success']
    total_failed = stats['food_failed'] + stats['recipe_failed']
    
    print(f"\n[TOTAL]TOTAL:")
    print(f"   [OK]Success: {total_success}")
    print(f"   [FAIL]Failed:  {total_failed}")
    print("=" * 60)


if __name__ == "__main__":
    print("\nStarting Tridosha Food Image Fetcher...\n")
    fetch_images(delay=1.0, max_retries=3)
    print("\nDone!\n")
