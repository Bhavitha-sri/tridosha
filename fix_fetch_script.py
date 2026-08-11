import re

path = r"c:\Users\velis\Downloads\tridosha\fetch_food_images.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace emojis with text equivalents to prevent UnicodeEncodeError on Windows
replacements = {
    "🌿 ": "",
    "✨ ": "",
    "📥 ": "[FETCH]",
    "✅ ": "[OK]",
    "⚠️ ": "[WARN]",
    "❌ ": "[FAIL]",
    "⏭️ ": "[SKIP]",
    "📊 ": "[STATS]",
    "🎯 ": "[TOTAL]"
}

new_content = content
for emoji, text in replacements.items():
    new_content = new_content.replace(emoji, text)

# Just in case some variants
new_content = new_content.replace("⚠️", "[WARN]")

if content != new_content:
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Fixed emojis in fetch_food_images.py")
