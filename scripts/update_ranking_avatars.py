import re

with open('profil_ranking_horizontal_ranking/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Siti's avatar
content = re.sub(
    r'<img alt="Siti Rahma".*?src="[^"]+".*?>',
    r'<img alt="Siti Rahma" class="w-full h-full object-cover" src="https://randomuser.me/api/portraits/women/44.jpg"/>',
    content
)

# Replace Andi's avatar
content = re.sub(
    r'<img alt="Andi Wijaya".*?src="[^"]+".*?>',
    r'<img alt="Andi Wijaya" class="w-full h-full object-cover" src="https://randomuser.me/api/portraits/men/32.jpg"/>',
    content
)

# Add ID to Anton's waste span
content = re.sub(
    r'<span class="text-\[10px\] font-bold text-purple-600">45 kg</span>',
    r'<span id="user-ranking-waste" class="text-[10px] font-bold text-purple-600">45 kg</span>',
    content
)

with open('profil_ranking_horizontal_ranking/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Avatars and IDs updated.")
