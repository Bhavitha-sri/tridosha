
import requests
import os
import django
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from recipes.models import Recipe

name = 'Classic Kitchari'
# This one is a known good ID for a food dish
url = 'https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=800'

print(f"Fetching final image for {name}...")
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
