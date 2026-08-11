
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from recipes.models import Recipe

recipes = Recipe.objects.all()
print(f"Total Recipes: {recipes.count()}")

# Get unique images
images = set()
for r in recipes:
    if r.image:
        images.add(r.image.name)
        file_path = r.image.path
        exists = os.path.exists(file_path)
        size = os.path.getsize(file_path) if exists else 0
        print(f"{r.name}: {r.image.name} ({size} bytes, Exists: {exists})")
    else:
        print(f"{r.name}: MISSING IMAGE")

print(f"\nUnique image files used: {len(images)}")
if recipes.count() == len(images) and len(images) == 18:
    print("\nALL RECIPES HAVE UNIQUE IMAGES!")
else:
    print("\nWARNING: Some recipes share images or are missing images.")
