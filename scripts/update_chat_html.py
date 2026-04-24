import re

with open('chat_petugas/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add hidden input for image upload
attach_btn_pattern = r'<button class="text-outline-variant hover:text-primary-container transition-colors ml-2 shrink-0".*?>\s*<span class="material-symbols-outlined".*?>attach_file</span>\s*</button>'
attach_btn_replacement = """<button id="chat-attach-btn" onclick="document.getElementById('chat-image-upload').click()" class="text-outline-variant hover:text-primary-container transition-colors ml-2 shrink-0">
<span class="material-symbols-outlined" data-icon="attach_file">attach_file</span>
</button>
<input type="file" id="chat-image-upload" accept="image/*" class="hidden" />"""

content = re.sub(attach_btn_pattern, attach_btn_replacement, content, flags=re.DOTALL)

with open('chat_petugas/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added image upload input to chat.")
