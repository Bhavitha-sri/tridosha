
import os
import django

# Set up Django environment first
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

# Now import Django models and or utilities
from django.template.loader import render_to_string
from django.test import RequestFactory
from django.contrib.auth.models import User
from recipes.views import recipe_list
from recipes.models import Recipe

def diagnose():
    factory = RequestFactory()
    # Use existing testuser or create one
    user = User.objects.filter(username='testuser').first()
    if not user:
        user = User.objects.create_user('testuser', 'test@example.com', 'password123')
    
    request = factory.get('/recipes/')
    request.user = user
    
    try:
        print("Attempting to render recipe_list view...")
        response = recipe_list(request)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Successfully rendered recipe_list!")
            # Check for specific content if needed
            content = response.content.decode('utf-8')
            if "Culinary Manuscripts" in content:
                print("Found 'Culinary Manuscripts' in output.")
            else:
                print("Warning: 'Culinary Manuscripts' NOT found in output.")
        else:
            print(f"Error: Rendered with status code {response.status_code}")
    except Exception as e:
        print(f"ERROR during rendering: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    diagnose()
