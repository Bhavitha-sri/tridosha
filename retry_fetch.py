
import requests
import os
import django
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from recipes.models import Recipe

FAILED_MAP = {
    'Tridoshic Kitchari': 'https://images.unsplash.com/photo-1626082927389-6cd937cdc507?w=800',
    'Classic Kitchari': 'https://images.unsplash.com/photo-1596040033229-a0b3b83b6a29?w=800',
    'Red Lentil Soup with Bitter Greens': 'https://images.unsplash.com/photo-1620706122118-220029ea967a?w=800', # Updated URL
    'Spicy Chickpea and Kale Stir-fry': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=800', # Updated URL
}

for name, url in FAILED_MAP.items():
    print(f"Retrying {name}...")
    try:
        response = requests.get(url, timeout=20)
        if response.status_code == 200:
            recipe = Recipe.objects.get(name=name)
            filename = f"recipe_{name.replace(' ', '_')}.jpg"
            recipe.image.save(filename, ContentFile(response.content), save=True)
            print(f"   SUCCESS - Saved as {filename}")
        else:
            print(f"   FAIL - Status {response.status_code}")
    except Exception as e:
        print(f"   ERROR: {e}")

print("Manual retry complete.")
