import os
import django
import sys

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from django.core.management import call_command

def run_notifications():
    print("--- Starting Tridosha Meal Reminders ---")
    try:
        call_command('send_meal_reminders')
        print("--- Process Completed Successfully ---")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_notifications()
