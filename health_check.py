#!/usr/bin/env python
"""
Tridosha Health Check Script
Runs comprehensive tests to verify everything is working
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tridosha.settings')
django.setup()

from django.core.management import call_command
from django.core import management
from django.conf import settings
import subprocess

def print_header(text):
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_success(text):
    print(f"[OK] {text}")

def print_error(text):
    print(f"[ERROR] {text}")

def print_warning(text):
    print(f"[WARNING] {text}")

def print_info(text):
    print(f"[INFO] {text}")

def main():
    print_header("TRIDOSHA HEALTH CHECK")
    print("Running comprehensive system tests...\n")
    
    errors = []
    warnings = []
    
    # Test 1: Django Check
    print_info("Test 1: Running Django system check...")
    try:
        call_command('check', verbosity=0)
        print_success("Django system check passed")
    except Exception as e:
        errors.append(f"Django check failed: {e}")
        print_error(f"Django check failed: {e}")
    
    # Test 2: Check Migrations
    print_info("\nTest 2: Checking database migrations...")
    try:
        from django.db.migrations.executor import MigrationExecutor
        from django.db import connections, DEFAULT_DB_ALIAS
        
        connection = connections[DEFAULT_DB_ALIAS]
        executor = MigrationExecutor(connection)
        targets = executor.loader.graph.leaf_nodes()
        plan = executor.migration_plan(targets)
        
        if plan:
            warnings.append(f"{len(plan)} unapplied migrations found")
            print_warning(f"{len(plan)} unapplied migrations found")
            print_info("Run: python manage.py migrate")
        else:
            print_success("All migrations applied")
    except Exception as e:
        errors.append(f"Migration check failed: {e}")
        print_error(f"Migration check failed: {e}")
    
    # Test 3: Check Static Files
    print_info("\nTest 3: Checking static files...")
    try:
        if os.path.exists(settings.STATIC_ROOT):
            file_count = sum(len(files) for _, _, files in os.walk(settings.STATIC_ROOT))
            print_success(f"Static files collected: {file_count} files")
        else:
            warnings.append("Static files not collected")
            print_warning("Static files not collected")
            print_info("Run: python manage.py collectstatic")
    except Exception as e:
        warnings.append(f"Static files check failed: {e}")
        print_warning(f"Static files check failed: {e}")
    
    # Test 4: Check Media Directory
    print_info("\nTest 4: Checking media directory...")
    try:
        if os.path.exists(settings.MEDIA_ROOT):
            print_success(f"Media directory exists: {settings.MEDIA_ROOT}")
        else:
            warnings.append("Media directory not found")
            print_warning("Media directory not found")
            print_info(f"Create: mkdir {settings.MEDIA_ROOT}")
    except Exception as e:
        warnings.append(f"Media check failed: {e}")
        print_warning(f"Media check failed: {e}")
    
    # Test 5: Check Templates
    print_info("\nTest 5: Checking templates...")
    try:
        template_dirs = settings.TEMPLATES[0]['DIRS']
        if template_dirs:
            for template_dir in template_dirs:
                if os.path.exists(template_dir):
                    template_count = sum(1 for _, _, files in os.walk(template_dir) 
                                       for f in files if f.endswith('.html'))
                    print_success(f"Templates found: {template_count} files")
                else:
                    warnings.append(f"Template directory not found: {template_dir}")
                    print_warning(f"Template directory not found: {template_dir}")
    except Exception as e:
        warnings.append(f"Template check failed: {e}")
        print_warning(f"Template check failed: {e}")
    
    # Test 6: Check Database Connection
    print_info("\nTest 6: Testing database connection...")
    try:
        from django.db import connection
        connection.ensure_connection()
        print_success("Database connection successful")
    except Exception as e:
        errors.append(f"Database connection failed: {e}")
        print_error(f"Database connection failed: {e}")
    
    # Test 7: Check Models
    print_info("\nTest 7: Checking models...")
    try:
        from diet_recommendations.models import Food
        from recipes.models import Recipe
        from user_profiles.models import UserProfile
        
        food_count = Food.objects.count()
        recipe_count = Recipe.objects.count()
        profile_count = UserProfile.objects.count()
        
        print_success(f"Foods: {food_count}, Recipes: {recipe_count}, Profiles: {profile_count}")
    except Exception as e:
        errors.append(f"Model check failed: {e}")
        print_error(f"Model check failed: {e}")
    
    # Test 8: Check Image Fetcher
    print_info("\nTest 8: Checking image fetcher...")
    try:
        if os.path.exists('fetch_food_images.py'):
            print_success("Image fetcher script found")
        else:
            warnings.append("Image fetcher script not found")
            print_warning("Image fetcher script not found")
    except Exception as e:
        warnings.append(f"Image fetcher check failed: {e}")
        print_warning(f"Image fetcher check failed: {e}")
    
    # Summary
    print_header("HEALTH CHECK SUMMARY")
    
    if errors:
        print(f"\n[ERROR] ERRORS FOUND: {len(errors)}")
        for error in errors:
            print(f"   - {error}")
    else:
        print("\n[OK] NO ERRORS FOUND")
    
    if warnings:
        print(f"\n[WARNING] WARNINGS: {len(warnings)}")
        for warning in warnings:
            print(f"   - {warning}")
    else:
        print("\n[OK] NO WARNINGS")
    
    if not errors and not warnings:
        print("\n" + "=" * 60)
        print("  SUCCESS! ALL SYSTEMS GO! YOUR APP IS READY TO USE!")
        print("=" * 60)
        print("\nNext steps:")
        print("  1. Run: python manage.py runserver")
        print("  2. Visit: http://localhost:8000")
        print("  3. (Optional) Run: python manage.py fetch_food_images")
    elif not errors:
        print("\n" + "=" * 60)
        print("  [OK] APP IS FUNCTIONAL (with minor warnings)")
        print("=" * 60)
        print("\nYou can proceed, but consider addressing the warnings.")
    else:
        print("\n" + "=" * 60)
        print("  [WARNING] PLEASE FIX ERRORS BEFORE PROCEEDING")
        print("=" * 60)
    
    print("\n")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
