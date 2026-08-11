
import requests
import os
import django
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from recipes.models import Recipe

FINAL_MAP = {
    'Tridoshic Kitchari': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800',
    'Classic Kitchari': 'https://images.unsplash.com/photo-1546793665-c74683c3c38d?w=800',
    'Red Lentil Soup with Bitter Greens': 'https://images.unsplash.com/photo-1547592166-23ac45744acd?w=800',
}

for name, url in FINAL_MAP.items():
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

print("Final retry complete.")
