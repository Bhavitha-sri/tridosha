
import os

file_path = r'c:\Users\velis\Downloads\tridosha\templates\recipes\recipe_list.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Sequential replacements for all broken patterns
replacements = [
    ('active_filters.dosha=="vata"', 'active_filters.dosha == "vata"'),
    ('active_filters.dosha=="pitta"', 'active_filters.dosha == "pitta"'),
    ('active_filters.dosha=="kapha"', 'active_filters.dosha == "kapha"'),
    ("active_filters.meal_type=='breakfast'", "active_filters.meal_type == 'breakfast'"),
    ("active_filters.meal_type=='lunch'", "active_filters.meal_type == 'lunch'"),
    ("active_filters.meal_type=='dinner'", "active_filters.meal_type == 'dinner'"),
    ("active_filters.meal_type=='snack'", "active_filters.meal_type == 'snack'"),
    ("active_filters.diet=='universal'", "active_filters.diet == 'universal'"),
    ("active_filters.diet=='vegetarian'", "active_filters.diet == 'vegetarian'"),
    ("active_filters.diet=='vegan'", "active_filters.diet == 'vegan'"),
    ("active_filters.diet=='gluten_free'", "active_filters.diet == 'gluten_free'"),
]

for old, new in replacements:
    content = content.replace(old, new)

# Also fix the unclosed tags found by trace_tags.py if they exist
# Based on previous view_file, some endif tags were malformed:
# Example: endif %}>
content = content.replace('selected{%\n                                         endif %}>', 'selected{% endif %}>')
content = content.replace('selected{% endif\n                                         %}>', 'selected{% endif %}>')
# Just in case there are more variations:
content = content.replace('selected{%\n                                        endif %}>', 'selected{% endif %}>')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Forced update of recipe_list.html completed.")
