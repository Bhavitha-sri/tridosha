from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from recipes.models import Recipe
import requests


class Command(BaseCommand):
    help = 'Download real food images for recipes from direct URLs'

    # Specific image URLs for each recipe (ONLY organic food items - pure ingredients/dishes no other items)
    RECIPE_IMAGE_MAP = {
        'Tridoshic Kitchari': 'https://images.pexels.com/photos/1092730/pexels-photo-1092730.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Classic Kitchari': 'https://images.pexels.com/photos/1092731/pexels-photo-1092731.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Spiced Oatmeal': 'https://images.pexels.com/photos/315707/pexels-photo-315707.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Warm Spiced Oatmeal': 'https://images.pexels.com/photos/1352533/pexels-photo-1352533.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Baked Sweet Potato with Ghee': 'https://images.pexels.com/photos/1092738/pexels-photo-1092738.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Sweet Potato and Mung Dal Soup': 'https://images.pexels.com/photos/1352533/pexels-photo-1352533.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Golden Red Lentil Soup': 'https://images.pexels.com/photos/821365/pexels-photo-821365.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Red Lentil Soup with Bitter Greens': 'https://images.pexels.com/photos/5639828/pexels-photo-5639828.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Cooling Cucumber Salad': 'https://images.pexels.com/photos/1092738/pexels-photo-1092738.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Steamed Basmati with Cooling Greens': 'https://images.pexels.com/photos/1092731/pexels-photo-1092731.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Mung Bean Salad with Cucumber': 'https://images.pexels.com/photos/1092730/pexels-photo-1092730.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Spicy Chickpea and Kale Stir-fry': 'https://images.pexels.com/photos/821365/pexels-photo-821365.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Baked Apple with Spices': 'https://images.pexels.com/photos/315707/pexels-photo-315707.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Coconut and Berry Smoothie Bowl': 'https://images.pexels.com/photos/1352533/pexels-photo-1352533.jpeg?auto=compress&cs=tinysrgb&w=600',
        'Butternut Squash Risotto (Ayurvedic)': 'https://images.pexels.com/photos/1092738/pexels-photo-1092738.jpeg?auto=compress&cs=tinysrgb&w=600',
    }

    def get_image_url_for_recipe(self, recipe):
        """Find a suitable image URL based on exact recipe name"""
        # Check for exact recipe name match first
        if recipe.name in self.RECIPE_IMAGE_MAP:
            return self.RECIPE_IMAGE_MAP[recipe.name]
        
        # Fallback to meal type
        meal_type_urls = {
            'breakfast': 'https://images.pexels.com/photos/315707/pexels-photo-315707.jpeg?auto=compress&cs=tinysrgb&w=400',
            'lunch': 'https://images.pexels.com/photos/1092730/pexels-photo-1092730.jpeg?auto=compress&cs=tinysrgb&w=400',
            'dinner': 'https://images.pexels.com/photos/821365/pexels-photo-821365.jpeg?auto=compress&cs=tinysrgb&w=400',
            'snack': 'https://images.pexels.com/photos/5632399/pexels-photo-5632399.jpeg?auto=compress&cs=tinysrgb&w=400',
        }
        
        return meal_type_urls.get(recipe.meal_type, 'https://images.pexels.com/photos/1092730/pexels-photo-1092730.jpeg?auto=compress&cs=tinysrgb&w=400')

    def download_image(self, recipe):
        """Download image from URL"""
        try:
            url = self.get_image_url_for_recipe(recipe)
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                content_type = response.headers.get('content-type', 'image/jpeg')
                ext = 'jpg' if 'jpeg' in content_type else 'png'
                return ContentFile(response.content, name=f'{recipe.name.replace(" ", "_")}.{ext}')
            
            return None
            
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Error for {recipe.name}: {str(e)}'))
            return None

    def handle(self, *args, **options):
        recipes_without_images = Recipe.objects.filter(image='')
        
        if not recipes_without_images.exists():
            self.stdout.write(self.style.SUCCESS('All recipes already have images!'))
            return
        
        success_count = 0
        
        for recipe in recipes_without_images:
            image_file = self.download_image(recipe)
            
            if image_file:
                try:
                    recipe.image.save(image_file.name, image_file, save=True)
                    success_count += 1
                    self.stdout.write(self.style.SUCCESS(f'✓ {recipe.name}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'✗ {recipe.name}: {str(e)}'))
            else:
                self.stdout.write(self.style.WARNING(f'⚠ Could not download: {recipe.name}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nTotal: {success_count}/{recipes_without_images.count()} images downloaded!'))
