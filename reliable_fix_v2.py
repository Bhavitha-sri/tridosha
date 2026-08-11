
import os
import re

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

# Use regex for more robust replacement of endif if they was split across lines
# Pattern: selected{% ... endif ... %} or similar
# Actually let's just use regex for the whole if block in filter
# Example: <option ... {% if ... %}selected{% endif %}>

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
    f.flush()
    os.fsync(f.fileno())

# Verify
with open(file_path, 'r', encoding='utf-8') as f:
    new_content = f.read()

if 'active_filters.dosha=="vata"' in new_content:
    print("STILL BROKEN!")
else:
    print("FIXED IN PYTHON MEMORY AND READ BACK FROM DISK!")

# Also fix the unclosed tags found by trace_tags.py
# Error: unmatched endblock at line 407
# Unclosed tags: block at line 4, if at line 75, 79, 90, 92, 96
# Wait, if I restored from git, maybe they are ALREADY closed?
# Let's check with trace_tags.py after this script.
