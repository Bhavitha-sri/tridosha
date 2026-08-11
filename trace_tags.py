
import re

file_path = r'c:\Users\velis\Downloads\tridosha\templates\recipes\recipe_list.html'

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

stack = []
for i, line in enumerate(lines):
    line_num = i + 1
    # Find all django tags
    tags = re.findall(r'\{% (.*?) %\}', line)
    for tag in tags:
        parts = tag.split()
        if not parts: continue
        tag_name = parts[0]
        
        if tag_name in ['if', 'for', 'block', 'with']:
            stack.append((tag_name, line_num))
        elif tag_name == 'endif':
            if not stack or stack[-1][0] != 'if':
                print(f"Error: unmatched endif at line {line_num}")
            else:
                stack.pop()
        elif tag_name == 'endfor':
            if not stack or stack[-1][0] != 'for':
                print(f"Error: unmatched endfor at line {line_num}")
            else:
                stack.pop()
        elif tag_name == 'endblock':
            if not stack or stack[-1][0] != 'block':
                print(f"Error: unmatched endblock at line {line_num}")
            else:
                stack.pop()
        elif tag_name == 'endwith':
            if not stack or stack[-1][0] != 'with':
                print(f"Error: unmatched endwith at line {line_num}")
            else:
                stack.pop()

if stack:
    print("Unclosed tags:")
    for tag, line in stack:
        print(f"  {tag} at line {line}")
else:
    print("All tags matched!")
