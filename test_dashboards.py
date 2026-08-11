
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from django.urls import reverse

def test_dashboards():
    client = Client()
    
    # Create test user
    username = 'test_dashboard_user'
    password = 'password123'
    user, created = User.objects.get_or_create(username=username)
    user.set_password(password)
    user.save()
    
    # Login
    client.login(username=username, password=password)
    
    dashboards = [
        reverse('accounts:dashboard'),
        reverse('progress_tracking:dashboard'),
    ]
    
    for url in dashboards:
        print(f"Testing URL: {url}")
        try:
            response = client.get(url)
            print(f"Status Code: {response.status_code}")
            if response.status_code != 200:
                print(f"Error on {url}: Status {response.status_code}")
                # print(response.content[:500])
        except Exception as e:
            print(f"Exception on {url}: {e}")

if __name__ == "__main__":
    test_dashboards()
