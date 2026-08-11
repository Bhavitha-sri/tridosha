
import re

file_path = r'c:\Users\velis\Downloads\tridosha\templates\recipes\recipe_list.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix spacing in if tags
# Pattern: {% if ... == '...' %} or {% if ... == "..." %}
# Specifically looking for the ones that are currently dense: == ' or == "
# Also fix the ones that are already dense: ==" or =='

fixed_content = re.sub(r'\{% if (.*?)==(["\'])(.*?)(["\']) %\}', r'{% if \1 == \2\3\4 %}', content)

# Check if anything changed
if content == fixed_content:
    print("No changes made by regex. Trying more direct replacement...")
    # Direct replacement for the specific ones I saw
    fixed_content = content.replace('active_filters.dosha=="vata"', 'active_filters.dosha == "vata"')
    fixed_content = fixed_content.replace('active_filters.dosha=="pitta"', 'active_filters.dosha == "pitta"')
    fixed_content = fixed_content.replace('active_filters.dosha=="kapha"', 'active_filters.dosha == "kapha"')
    fixed_content = fixed_content.replace("active_filters.meal_type=='breakfast'", "active_filters.meal_type == 'breakfast'")
    fixed_content = fixed_content.replace("active_filters.meal_type=='lunch'", "active_filters.meal_type == 'lunch'")
    fixed_content = fixed_content.replace("active_filters.meal_type=='dinner'", "active_filters.meal_type == 'dinner'")
    fixed_content = fixed_content.replace("active_filters.meal_type=='snack'", "active_filters.meal_type == 'snack'")
    fixed_content = fixed_content.replace("active_filters.diet=='universal'", "active_filters.diet == 'universal'")
    fixed_content = fixed_content.replace("active_filters.diet=='vegetarian'", "active_filters.diet == 'vegetarian'")
    fixed_content = fixed_content.replace("active_filters.diet=='vegan'", "active_filters.diet == 'vegan'")
    fixed_content = fixed_content.replace("active_filters.diet=='gluten_free'", "active_filters.diet == 'gluten_free'")

if content != fixed_content:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(fixed_content)
    print("Successfully updated recipe_list.html")
else:
    print("Failed to find any content to replace.")
