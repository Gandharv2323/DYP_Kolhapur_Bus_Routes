import re

names = [
    "Islampur", "ashta", "Sangli", "ichalkaranji", "shivanak wadi", "hupri", 
    "vasagade", "kenwade", "kagal", "gokulshigaon MIDC", "gargoti", "mudaltittha", 
    "shyewadi", "bhogavti", "rashi ade", "kuditre", "kale", "Malkapur", "bidshed", 
    "kotoli", "nana patil nagar", "shalini pales", "washing naka", "nagaon", 
    "shantiniketan", "kalamba", "Hockey Stadium", "Sambhaji Nagar"
]

filepath = r'c:\Users\shind\Downloads\Bus_Route_DYP-main\Bus_Route_DYP-main\index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

def replace_a_tag(match):
    block = match.group(0)
    img_match = re.search(r"url\('(\d+)\.png'\)", block)
    if img_match:
        index = int(img_match.group(1)) - 1
        if 0 <= index < len(names):
            name = names[index]
            block = re.sub(r'\s*data-name="[^"]*"', '', block)
            block = re.sub(r'target="_blank"', f'target="_blank" data-name="{name}"', block)
    return block

pattern = re.compile(r'<a\s+href="[^"]*"\s+target="_blank"[^>]*>.*?</a>', re.DOTALL)
new_content = pattern.sub(replace_a_tag, content)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Names updated successfully!")
