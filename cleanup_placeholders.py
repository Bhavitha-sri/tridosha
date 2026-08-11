
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from recipes.models import Recipe

# Known placeholder file sizes in bytes
PLACEHOLDER_SIZES = [49502, 84902, 158572]

media_root = os.path.join(os.getcwd(), 'media', 'recipes')
print(f"Checking directory: {media_root}")

recipes_updated = 0
files_deleted = 0

for recipe in Recipe.objects.all():
    if recipe.image:
        image_path = recipe.image.path
        if os.path.exists(image_path):
            file_size = os.path.getsize(image_path)
            if file_size in PLACEHOLDER_SIZES:
                print(f"Found placeholder for {recipe.name}: {os.path.basename(image_path)} ({file_size} bytes)")
                
                # Clear from DB
                recipe.image = None
                recipe.save()
                recipes_updated += 1
                
                # Delete from disk (if not used by others, but recipes usually have unique paths)
                try:
                    os.remove(image_path)
                    files_deleted += 1
                except Exception as e:
                    print(f"Error deleting {image_path}: {e}")

print(f"Cleanup complete. Recipes updated: {recipes_updated}, Files deleted: {files_deleted}")
