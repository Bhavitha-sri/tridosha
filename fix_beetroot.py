path = r"c:\Users\velis\Downloads\tridosha\fetch_food_images.py"
try:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Fix broken URL
    orig_url = 'https://images.unsplash.com/photo-1570544820299-1f9c9c0b8f7f?w=400'
    # Use Pomegranate URL (red) as substitute since Sweet Potato is orange
    new_url = 'https://images.unsplash.com/photo-1615485500704-8e990f9900f7?w=400' 

    if orig_url in content:
        content = content.replace(orig_url, new_url)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Fixed Beetroot URL")
    else:
        print("Beetroot URL not found or already fixed")
except Exception as e:
    print(f"Error: {e}")
