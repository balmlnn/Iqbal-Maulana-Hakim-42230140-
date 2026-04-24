import re

with open('profil_ranking_horizontal_ranking/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the static leaderboard container with an empty one with an ID
pattern = r'<div class="flex items-end justify-center gap-2 px-1 pt-4 pb-2">.*?</div>\s*</div>\s*</div>\s*<div class="w-full h-px bg-surface-variant -mt-2"></div>'
new_container = """<div class="flex items-end justify-center gap-2 px-1 pt-4 pb-2" id="leaderboard-container"></div>
<div class="w-full h-px bg-surface-variant -mt-2"></div>"""

content = re.sub(pattern, new_container, content, flags=re.DOTALL)

with open('profil_ranking_horizontal_ranking/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("HTML leaderboard container updated.")
