
import os

orig_path = r'c:\Users\velis\Downloads\tridosha\templates\recipes\recipe_list.html'
fixed_path = r'c:\Users\velis\Downloads\tridosha\templates\recipes\recipe_list_fixed.html'

with open(orig_path, 'r', encoding='utf-8') as f:
    content = f.read()

# sequential replacements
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
    # Fix the endif tags that were likely broken by previous multi_replace
    ('selected{% endif', 'selected{% endif %}'),
    ('selected{% endif %}', 'selected{% endif %}'), # double check
    ('endif %}>', '{% endif %}>'),
]

for old, new in replacements:
    content = content.replace(old, new)

# Cleanup the double %}%} if any occurred
content = content.replace('%} %}', '%}')
content = content.replace('%}%}', '%}')

# Write to a NEW file first
with open(fixed_path, 'w', encoding='utf-8') as f:
    f.write(content)

# Verify the new file
with open(fixed_path, 'r', encoding='utf-8') as f:
    verify_content = f.read()

if 'active_filters.dosha=="vata"' not in verify_content:
    print("Verification success: Fixed content is in the new file.")
    # Now replace the old file
    os.replace(fixed_path, orig_path)
    print("Successfully replaced recipe_list.html with fixed version.")
else:
    print("Verification FAILED: Content was not fixed in the new file!")
