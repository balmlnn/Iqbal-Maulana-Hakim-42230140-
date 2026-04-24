import re

with open('profil_ranking_horizontal_ranking/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

modal_html = """
<!-- Logout Confirmation Modal -->
<div id="logout-modal" class="fixed inset-0 z-[110] flex items-center justify-center hidden px-4">
    <!-- Backdrop -->
    <div id="logout-backdrop" class="absolute inset-0 bg-on-background/60 opacity-0 transition-opacity duration-300 backdrop-blur-sm" onclick="closeLogoutModal()"></div>
    
    <!-- Modal Content -->
    <div id="logout-content" class="bg-surface-container-lowest w-full max-w-sm rounded-3xl p-lg relative z-10 transform scale-95 opacity-0 transition-all duration-300 flex flex-col items-center shadow-2xl">
        <div class="w-16 h-16 bg-error-container/30 rounded-full flex items-center justify-center mb-4">
            <span class="material-symbols-outlined text-error text-3xl">logout</span>
        </div>
        <h3 class="font-headline-md text-headline-md text-on-surface text-center mb-2">Keluar Aplikasi?</h3>
        <p class="font-body-sm text-body-sm text-on-surface-variant text-center mb-6">Apakah Anda yakin ingin keluar dari akun SampahCuan?</p>
        
        <div class="flex gap-sm w-full">
            <button onclick="closeLogoutModal()" class="flex-1 h-12 bg-surface-variant text-on-surface-variant rounded-xl font-title-sm text-title-sm hover:bg-surface-container-highest transition-colors active:scale-95">Batal</button>
            <button onclick="confirmLogout()" class="flex-1 h-12 bg-error text-on-error rounded-xl font-title-sm text-title-sm hover:bg-error/90 transition-colors active:scale-95 shadow-md">Keluar</button>
        </div>
    </div>
</div>
"""

if 'id="logout-modal"' not in content:
    content = content.replace('</main>', f'</main>\n{modal_html}')

with open('profil_ranking_horizontal_ranking/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Logout modal added.")
