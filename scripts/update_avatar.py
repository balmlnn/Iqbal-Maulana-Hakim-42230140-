import re

# 1. Update chat_petugas
with open('chat_petugas/code.html', 'r', encoding='utf-8') as f:
    content = f.read()
content = re.sub(r'src="https://lh3\.googleusercontent\.com/aida-public/[^"]+"', 'src="assets/admin_avatar.png"', content)
with open('chat_petugas/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

# 2. Update app.js admin avatar
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()
app_js = re.sub(r'src="https://lh3\.googleusercontent\.com/aida-public/[^"]+"', 'src="assets/admin_avatar.png"', app_js)
with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Updated admin avatars.")
