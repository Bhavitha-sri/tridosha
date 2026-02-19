from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from recipes.models import Recipe
import requests

class Command(BaseCommand):
    help = 'Download real food images for recipes from direct URLs'

    # Mapping of recipe keywords to free image URLs (from Unsplash, Pexels, etc.)
    RECIPE_IMAGE_MAP = {
        'kitchari': 'https://images.unsplash.com/photo-1596040306879-aaeef4d6b72e?w=400&q=80',  # Indian curry
        'oatmeal': 'https://images.unsplash.com/photo-1533521521415-a7d82adcb475?w=400&q=80',  # Oatmeal breakfast
        'sweet potato': 'https://images.unsplash.com/photo-1599599810694-b5ac4dd5ccce?w=400&q=80',  # Baked sweet potato
        'lentil': 'https://images.unsplash.com/photo-1537506903f77450c0eec263ed7c0e6eaea5a3cf?w=400&q=80',  # Lentil soup
        'cucumber': 'https://images.unsplash.com/photo-1584622181473-72169630bfba?w=400&q=80',  # Salad
        'chickpea': 'https://images.unsplash.com/photo-1546062407-a119a0874e50?w=400&q=80',  # Healthy bowl
        'squash': 'https://images.unsplash.com/photo-1633019362297-c71c1e8af3b0?w=400&q=80',  # Risotto/grain bowl
        'smoothie': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&q=80',  # Bowl
        'apple': 'https://images.unsplash.com/photo-1560707303-4e980ce876ad?w=400&q=80',  # Baked apple
        'basmati': 'https://images.unsplash.com/photo-1589082102109-f2cbe7e211a4?w=400&q=80',  # Rice dish
        'mung': 'https://images.unsplash.com/photo-1596040306879-aaeef4d6b72e?w=400&q=80',  # Dal/curry
        'soup': 'https://images.unsplash.com/photo-1537003211169-0a1dd7228f2d?w=400&q=80',  # Soup bowl
        'salad': 'https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=400&q=80',  # Fresh salad
        'bowl': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=400&q=80',  # Food bowl
        'stir': 'https://images.unsplash.com/photo-1609501676725-7186f017a4b8?w=400&q=80',  # Stir fry
    }

    def get_image_url_for_recipe(self, recipe):
        """Find a suitable image URL based on recipe name"""
        recipe_name_lower = recipe.name.lower()
        
        # Try exact phrase matching first
        for keyword, url in self.RECIPE_IMAGE_MAP.items():
            if keyword in recipe_name_lower:
                return url
        
        # Fallback to meal type
        meal_type_urls = {
            'breakfast': 'https://images.unsplash.com/photo-1533521521415-a7d82adcb475?w=400&q=80',
            'lunch': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=400&q=80',
            'dinner': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80',
            'snack': 'https://images.unsplash.com/photo-1543256294-5d6b1c3c0d2b?w=400&q=80',
        }
        
        return meal_type_urls.get(recipe.meal_type, 
            'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=400&q=80')

    def download_image(self, recipe):
        """Download image from URL"""
        try:
            url = self.get_image_url_for_recipe(recipe)
            
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                # Determine file format from content-type or URL
                content_type = response.headers.get('content-type', 'image/jpeg')
                ext = 'jpg' if 'jpeg' in content_type else 'png'
                
                return ContentFile(response.content, name=f'{recipe.name.replace(" ", "_")}.{ext}')
            
            return None
            
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Error downloading for {recipe.name}: {str(e)}'))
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
                    self.stdout.write(self.style.SUCCESS(f'✓ Downloaded: {recipe.name}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'✗ Failed to save {recipe.name}: {str(e)}'))
            else:
                self.stdout.write(self.style.WARNING(f'⚠ Could not download: {recipe.name}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully downloaded {success_count}/{recipes_without_images.count()} recipe images!'))

        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Error downloading from Spoonacular: {str(e)}'))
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
                    self.stdout.write(self.style.SUCCESS(f'✓ Downloaded: {recipe.name}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'✗ Failed to save {recipe.name}: {str(e)}'))
            else:
                self.stdout.write(self.style.WARNING(f'⚠ Could not download: {recipe.name}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully downloaded {success_count}/{recipes_without_images.count()} recipe images!'))
