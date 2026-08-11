
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User

def test_all_dashboards():
    client = Client()
    u, _ = User.objects.get_or_create(username='test_err')
    client.force_login(u)
    
    urls = [
        '/accounts/dashboard/',
        '/progress/dashboard/',
        '/diet/',
        '/meal-plans/',
        '/shopping/',
        '/guidance/',
        '/recipes/',
    ]
    
    for url in urls:
        try:
            r = client.get(url)
            print(f"{url}: {r.status_code}")
            if r.status_code != 200:
                print(f"FAILED: {url}")
        except Exception as e:
            print(f"EXCEPTION: {url} -> {e}")

if __name__ == "__main__":
    test_all_dashboards()
