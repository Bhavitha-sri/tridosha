"""
Django management command to fetch food images
Usage: python manage.py fetch_food_images
"""
from django.core.management.base import BaseCommand
import requests
from django.core.files.base import ContentFile
import time

from diet_recommendations.models import Food
from recipes.models import Recipe


class Command(BaseCommand):
    help = 'Fetches images for foods and recipes from Unsplash'

    def add_arguments(self, parser):
        parser.add_argument(
            '--delay',
            type=float,
            default=1.0,
            help='Delay between requests in seconds (default: 1.0)'
        )
        parser.add_argument(
            '--retries',
            type=int,
            default=3,
            help='Maximum number of retries for failed downloads (default: 3)'
        )
        parser.add_argument(
            '--foods-only',
            action='store_true',
            help='Only fetch images for foods, skip recipes'
        )
        parser.add_argument(
            '--recipes-only',
            action='store_true',
            help='Only fetch images for recipes, skip foods'
        )

    def handle(self, *args, **options):
        delay = options['delay']
        max_retries = options['retries']
        foods_only = options['foods_only']
        recipes_only = options['recipes_only']

        # Import the image map
        from fetch_food_images import FOOD_IMAGE_MAP

        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('TRIDOSHA FOOD IMAGE FETCHER'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(f"Total images in map: {len(FOOD_IMAGE_MAP)}\n")

        stats = {
            'food_success': 0,
            'food_failed': 0,
            'food_skipped': 0,
            'recipe_success': 0,
            'recipe_failed': 0,
            'recipe_skipped': 0,
        }

        # Process Foods
        if not recipes_only:
            self.stdout.write(self.style.SUCCESS('\n' + '=' * 60))
            self.stdout.write(self.style.SUCCESS('PROCESSING FOODS'))
            self.stdout.write(self.style.SUCCESS('=' * 60))
            
            foods = Food.objects.filter(image='')
            self.stdout.write(f"Found {foods.count()} foods without images\n")

            for food in foods:
                if food.name in FOOD_IMAGE_MAP:
                    url = FOOD_IMAGE_MAP[food.name]
                    self.stdout.write(f"📥 Fetching: {food.name}")
                    self.stdout.write(f"   URL: {url[:60]}...")

                    success = False
                    for attempt in range(max_retries):
                        try:
                            response = requests.get(url, timeout=15)
                            if response.status_code == 200:
                                filename = f"{food.name.replace(' ', '_').replace('(', '').replace(')', '')}.jpg"
                                food.image.save(filename, ContentFile(response.content), save=True)
                                self.stdout.write(self.style.SUCCESS(f"   ✅ SUCCESS - Saved as {filename}"))
                                stats['food_success'] += 1
                                success = True
                                break
                            else:
                                self.stdout.write(self.style.WARNING(f"   ⚠️  Attempt {attempt + 1}: Status {response.status_code}"))
                        except Exception as e:
                            self.stdout.write(self.style.WARNING(f"   ⚠️  Attempt {attempt + 1}: {str(e)[:50]}"))

                        if attempt < max_retries - 1:
                            time.sleep(delay)

                    if not success:
                        self.stdout.write(self.style.ERROR(f"   ❌ FAILED after {max_retries} attempts"))
                        stats['food_failed'] += 1

                    time.sleep(delay)
                else:
                    self.stdout.write(f"⏭️  Skipped: {food.name} (not in image map)")
                    stats['food_skipped'] += 1

        # Process Recipes
        if not foods_only:
            self.stdout.write(self.style.SUCCESS('\n' + '=' * 60))
            self.stdout.write(self.style.SUCCESS('PROCESSING RECIPES'))
            self.stdout.write(self.style.SUCCESS('=' * 60))
            
            recipes = Recipe.objects.filter(image='')
            self.stdout.write(f"Found {recipes.count()} recipes without images\n")

            for recipe in recipes:
                if recipe.name in FOOD_IMAGE_MAP:
                    url = FOOD_IMAGE_MAP[recipe.name]
                    self.stdout.write(f"📥 Fetching: {recipe.name}")
                    self.stdout.write(f"   URL: {url[:60]}...")

                    success = False
                    for attempt in range(max_retries):
                        try:
                            response = requests.get(url, timeout=15)
                            if response.status_code == 200:
                                filename = f"recipe_{recipe.name.replace(' ', '_')}.jpg"
                                recipe.image.save(filename, ContentFile(response.content), save=True)
                                self.stdout.write(self.style.SUCCESS(f"   ✅ SUCCESS - Saved as {filename}"))
                                stats['recipe_success'] += 1
                                success = True
                                break
                            else:
                                self.stdout.write(self.style.WARNING(f"   ⚠️  Attempt {attempt + 1}: Status {response.status_code}"))
                        except Exception as e:
                            self.stdout.write(self.style.WARNING(f"   ⚠️  Attempt {attempt + 1}: {str(e)[:50]}"))

                        if attempt < max_retries - 1:
                            time.sleep(delay)

                    if not success:
                        self.stdout.write(self.style.ERROR(f"   ❌ FAILED after {max_retries} attempts"))
                        stats['recipe_failed'] += 1

                    time.sleep(delay)
                else:
                    self.stdout.write(f"⏭️  Skipped: {recipe.name} (not in image map)")
                    stats['recipe_skipped'] += 1

        # Print Summary
        self.stdout.write(self.style.SUCCESS('\n' + '=' * 60))
        self.stdout.write(self.style.SUCCESS('SUMMARY'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        self.stdout.write(f"\n📊 FOODS:")
        self.stdout.write(f"   ✅ Success: {stats['food_success']}")
        self.stdout.write(f"   ❌ Failed:  {stats['food_failed']}")
        self.stdout.write(f"   ⏭️  Skipped: {stats['food_skipped']}")

        self.stdout.write(f"\n📊 RECIPES:")
        self.stdout.write(f"   ✅ Success: {stats['recipe_success']}")
        self.stdout.write(f"   ❌ Failed:  {stats['recipe_failed']}")
        self.stdout.write(f"   ⏭️  Skipped: {stats['recipe_skipped']}")

        total_success = stats['food_success'] + stats['recipe_success']
        total_failed = stats['food_failed'] + stats['recipe_failed']

        self.stdout.write(f"\n🎯 TOTAL:")
        self.stdout.write(self.style.SUCCESS(f"   ✅ Success: {total_success}"))
        if total_failed > 0:
            self.stdout.write(self.style.ERROR(f"   ❌ Failed:  {total_failed}"))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        
        if total_success > 0:
            self.stdout.write(self.style.SUCCESS(f'\n✨ Successfully fetched {total_success} images!'))
        if total_failed > 0:
            self.stdout.write(self.style.WARNING(f'\n⚠️  {total_failed} images failed to download. Check URLs or network connection.'))
