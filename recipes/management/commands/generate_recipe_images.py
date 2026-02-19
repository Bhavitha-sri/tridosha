from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont
import io
import os
from recipes.models import Recipe
import random


class Command(BaseCommand):
    help = 'Generate and assign placeholder images to recipes'

    def get_recipe_color(self, recipe):
        """Get color based on primary dosha effect"""
        if recipe.vata_effect == 'balances':
            return (102, 126, 234)  # Purple for Vata
        elif recipe.pitta_effect == 'balances':
            return (245, 101, 101)  # Red for Pitta
        elif recipe.kapha_effect == 'balances':
            return (72, 187, 120)  # Green for Kapha
        else:
            return (237, 137, 54)  # Orange for neutral

    def get_recipe_icon(self, recipe):
        """Get emoji/icon based on meal type"""
        icons = {
            'breakfast': '🌅',
            'lunch': '🥘',
            'dinner': '🍽️',
            'snack': '🍪',
        }
        return icons.get(recipe.meal_type, '🍲')

    def create_recipe_image(self, recipe):
        """Create a placeholder image for a recipe"""
        width, height = 400, 300
        
        # Get base color
        base_color = self.get_recipe_color(recipe)
        
        # Lighten the color for better text visibility
        r = int(base_color[0] + (255 - base_color[0]) * 0.4)
        g = int(base_color[1] + (255 - base_color[1]) * 0.4)
        b = int(base_color[2] + (255 - base_color[2]) * 0.4)
        img = Image.new('RGB', (width, height), color=(r, g, b))
        
        draw = ImageDraw.Draw(img)
        
        # Try to use a nice font, fallback to default
        try:
            title_font = ImageFont.truetype("arial.ttf", 32)
            subtitle_font = ImageFont.truetype("arial.ttf", 18)
        except (OSError, IOError):
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
        
        # Draw emoji/icon
        icon = self.get_recipe_icon(recipe)
        draw.text((width // 2 - 40, 40), icon, fill=(255, 255, 255), font=title_font)
        
        # Draw recipe name (wrapped)
        recipe_name = recipe.name
        lines = []
        words = recipe_name.split()
        current_line = []
        
        for word in words:
            current_line.append(word)
            test_text = ' '.join(current_line)
            bbox = draw.textbbox((0, 0), test_text, font=subtitle_font)
            if bbox[2] - bbox[0] > width - 40:
                if len(current_line) > 1:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(test_text)
                    current_line = []
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Draw wrapped text in center
        y_offset = height // 2 - len(lines) * 20
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=subtitle_font)
            text_width = bbox[2] - bbox[0]
            x = (width - text_width) // 2
            draw.text((x, y_offset), line, fill=(255, 255, 255), font=subtitle_font)
            y_offset += 40
        
        # Draw meal type at bottom
        meal_type = recipe.get_meal_type_display()
        bbox = draw.textbbox((0, 0), meal_type, font=subtitle_font)
        text_width = bbox[2] - bbox[0]
        draw.text(((width - text_width) // 2, height - 50), meal_type, fill=(255, 255, 255), font=subtitle_font)
        
        # Convert to file
        img_io = io.BytesIO()
        img.save(img_io, format='PNG')
        img_io.seek(0)
        
        return ContentFile(img_io.getvalue(), name=f'{recipe.name.replace(" ", "_")}.png')

    def handle(self, *args, **options):
        recipes_without_images = Recipe.objects.filter(image='')
        
        if not recipes_without_images.exists():
            self.stdout.write(self.style.SUCCESS('All recipes already have images!'))
            return
        
        count = 0
        for recipe in recipes_without_images:
            try:
                image_file = self.create_recipe_image(recipe)
                recipe.image.save(image_file.name, image_file, save=True)
                count += 1
                self.stdout.write(self.style.SUCCESS(f'✓ Generated image for: {recipe.name}'))
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'✗ Failed to generate image for {recipe.name}: {str(e)}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully generated {count} recipe images!'))
