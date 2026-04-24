import re

# 1. Update profil_ranking_horizontal_ranking
with open('profil_ranking_horizontal_ranking/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the main profile image to add ID
content = re.sub(
    r'<img alt="Budi Santoso" class="w-full h-full object-cover".*?src="[^"]+"',
    r'<img id="user-profile-img-main" alt="Anton" class="w-full h-full object-cover" src="https://lh3.googleusercontent.com/aida-public/AB6AXuC_2Za9wyGSpGlTbNSUV_J4pDftrTKpZkWkpxAixcgcbWFX-rLzyR8LsWLHnSLAYheN8wv1klxD1guIxNcuGHJI8GAWsyHNb8_4CnIpsSkpdg6qlHQDnYv88NlJ1evFiOHutO0Q3m3r8_e3WlMrtRBhvCd7i6D8HacARxfuW7H5ibozvOfsy_vS4CSkDx3E2X7CcPIruyn82IzhG-_-tV-fGZIOFs_GGyJj3Sou5HsKtGl9gKkn9vfFmnayUib7heNNdAXgQHQSA-JX"',
    content
)

# Replace the edit button to add onclick and the hidden input
edit_btn_pattern = r'<button class="absolute top-0 right-0 transform translate-x-1 -translate-y-1[^>]+>.*?<\/button>'
edit_btn_replacement = """<button onclick="document.getElementById('profile-upload').click()" class="absolute top-0 right-0 transform translate-x-1 -translate-y-1 w-8 h-8 rounded-full bg-white shadow-md border border-inverse-on-surface flex items-center justify-center hover:bg-surface-container-low transition-colors z-20">
<span class="material-symbols-outlined text-[18px] text-primary-container" style="font-variation-settings: 'wght' 600;">edit</span>
</button>
<input type="file" id="profile-upload" accept="image/*" class="hidden" />"""
content = re.sub(edit_btn_pattern, edit_btn_replacement, content, flags=re.DOTALL)

# Add ID to the ranking image (Rank 3: Anton)
content = re.sub(
    r'<img alt="Anton" class="w-full h-full object-cover".*?src="[^"]+"',
    r'<img id="user-profile-img-rank" alt="Anton" class="w-full h-full object-cover" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCBIGEU7dwEEvMt2tkCnAg0YosAhWSIMjS279MdWWoevVajqMJY5ZZdBznLUg1_HPF754dIscogcD40TNUFX82TJCP4C-25jYMsQmaEXZ4cOsPyMfhODbqB6LRF1dk-1AA3by7z9dxcn-Xj0Di-2y9WSakvEDJCu2VLY_r8mYdq0_bDVIUXuhkVWXyLhKvYV2gnHNT3JbJjg3yolgWjmXDyfvpoHsvr2a4N5j-1S2cgMPeU8SCr4J3XW1WRZJdOKgDZQOJHfI6PVPLA"',
    content
)

with open('profil_ranking_horizontal_ranking/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

# 2. Update home_dashboard
with open('home_dashboard/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(
    r'<img alt="User profile photo" class="w-10 h-10 rounded-full object-cover border-2 border-primary-container".*?src="[^"]+"',
    r'<img id="user-profile-img-home" alt="User profile photo" class="w-10 h-10 rounded-full object-cover border-2 border-primary-container" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDIvHB_UsXDOufgbkfSfE5BXr1tdel3q195awhb8JLmCtZZ3cOlzpWj4Nu3VMNYMWBYLHPWI73jMx1oB-Al71klqfhEGaO2AZiewGQxRTqj7VuduzkO8Rx_jKkP9ckg2VmQhR7KgqWNQQClVts9YWQF9OVLAF4JF5xqqwI38kdawMdTMBBXRBJHi-MYCZQycOQRb19tZqrRz8XGx3LcL6Dn-ozfCm7Khf9nnRvNOjSzNBxxd-zr9Icrsum9O_sLltyyTMl2n9-Szwm0"',
    content
)

with open('home_dashboard/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated profile HTML logic.")
