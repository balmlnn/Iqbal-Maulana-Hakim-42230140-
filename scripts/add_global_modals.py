import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Bell Icon in Home Dashboard
bell_pattern = r'<button class="text-zinc-400 dark:text-zinc-600 hover:bg-zinc-100 dark:hover:bg-zinc-800 transition-colors active:scale-95 duration-200 p-2 rounded-full relative"[^>]*>\s*<span class="material-symbols-outlined"[^>]*>notifications<\/span>\s*<span class="absolute top-2 right-2 w-2 h-2 bg-error rounded-full"><\/span>\s*<\/button>'
new_bell = """<button onclick="openGlobalNotificationsModal()" class="text-zinc-400 dark:text-zinc-600 hover:bg-zinc-100 dark:hover:bg-zinc-800 transition-colors active:scale-95 duration-200 p-2 rounded-full relative">
<span class="material-symbols-outlined" style='font-variation-settings: "FILL" 0;'>notifications</span>
<span class="absolute top-2 right-2 w-2 h-2 bg-error rounded-full"></span>
</button>"""
content = re.sub(bell_pattern, new_bell, content, flags=re.DOTALL)

# 2. Update Settings Icon in Profile
settings_pattern = r'<button class="flex items-center justify-center w-10 h-10 rounded-full bg-white/80 backdrop-blur-sm shadow-sm border border-inverse-on-surface hover:bg-white transition-colors"[^>]*>\s*<span class="material-symbols-outlined text-on-surface-variant"[^>]*>settings<\/span>\s*<\/button>'
new_settings = """<button onclick="openGlobalSettingsModal()" class="flex items-center justify-center w-10 h-10 rounded-full bg-white/80 backdrop-blur-sm shadow-sm border border-inverse-on-surface hover:bg-white transition-colors">
<span class="material-symbols-outlined text-on-surface-variant">settings</span>
</button>"""
content = re.sub(settings_pattern, new_settings, content, flags=re.DOTALL)

# 3. Add Modals before </body>
modals_html = """
<!-- Global Notifications Modal -->
<div id="global-notifications-modal" class="fixed inset-0 z-[120] flex items-end justify-center hidden">
    <div id="global-notifications-backdrop" class="absolute inset-0 bg-on-background/40 opacity-0 transition-opacity duration-300" onclick="closeGlobalNotificationsModal()"></div>
    <div id="global-notifications-content" class="bg-surface-container-lowest w-full max-w-md rounded-t-3xl p-lg relative z-10 transform translate-y-full transition-transform duration-300 flex flex-col max-h-[85vh] overflow-hidden">
        <div class="w-12 h-1 bg-outline-variant rounded-full mx-auto mb-4 shrink-0"></div>
        <div class="flex items-center justify-between shrink-0 mb-4">
            <h3 class="font-headline-md text-headline-md text-on-surface">Notifikasi</h3>
            <button onclick="closeGlobalNotificationsModal()" class="w-8 h-8 rounded-full bg-surface-container-high flex items-center justify-center">
                <span class="material-symbols-outlined text-[18px]">close</span>
            </button>
        </div>
        <div class="overflow-y-auto flex-1 flex flex-col gap-sm no-scrollbar">
            <!-- Notif Item 1 -->
            <div class="p-md bg-primary-container/10 border border-primary-container/20 rounded-xl flex gap-3">
                <div class="w-10 h-10 rounded-full bg-primary-container text-white flex items-center justify-center shrink-0">
                    <span class="material-symbols-outlined">recycling</span>
                </div>
                <div>
                    <h4 class="font-title-sm text-on-surface">Setor Sampah Berhasil!</h4>
                    <p class="font-body-sm text-on-surface-variant text-[13px] mt-1">Sobat Eco, 5kg sampah plastik Anda telah kami terima. Saldo Rp 15.000 telah masuk.</p>
                    <span class="font-body-sm text-[11px] text-outline mt-2 block">Baru saja</span>
                </div>
            </div>
            <!-- Notif Item 2 -->
            <div class="p-md bg-surface-container-lowest border border-surface-variant rounded-xl flex gap-3">
                <div class="w-10 h-10 rounded-full bg-secondary-container text-on-secondary-container flex items-center justify-center shrink-0">
                    <span class="material-symbols-outlined">payments</span>
                </div>
                <div>
                    <h4 class="font-title-sm text-on-surface">Penukaran Poin Berhasil</h4>
                    <p class="font-body-sm text-on-surface-variant text-[13px] mt-1">Penukaran 500 Poin ke saldo dompet telah diproses. Cek dompet Anda sekarang.</p>
                    <span class="font-body-sm text-[11px] text-outline mt-2 block">2 Hari yang lalu</span>
                </div>
            </div>
            <!-- Notif Item 3 -->
            <div class="p-md bg-surface-container-lowest border border-surface-variant rounded-xl flex gap-3">
                <div class="w-10 h-10 rounded-full bg-surface-container-high text-on-surface-variant flex items-center justify-center shrink-0">
                    <span class="material-symbols-outlined">calendar_month</span>
                </div>
                <div>
                    <h4 class="font-title-sm text-on-surface">Pengingat Jadwal</h4>
                    <p class="font-body-sm text-on-surface-variant text-[13px] mt-1">Jangan lupa siapkan sampah Anda! Petugas akan datang pada tanggal 5 Mei 2026.</p>
                    <span class="font-body-sm text-[11px] text-outline mt-2 block">1 Minggu yang lalu</span>
                </div>
            </div>
        </div>
    </div>
</div>

<!-- Global Settings Modal -->
<div id="global-settings-modal" class="fixed inset-0 z-[120] flex items-end justify-center hidden">
    <div id="global-settings-backdrop" class="absolute inset-0 bg-on-background/40 opacity-0 transition-opacity duration-300" onclick="closeGlobalSettingsModal()"></div>
    <div id="global-settings-content" class="bg-surface-container-lowest w-full max-w-md rounded-t-3xl p-lg relative z-10 transform translate-y-full transition-transform duration-300 flex flex-col max-h-[85vh] overflow-hidden">
        <div class="w-12 h-1 bg-outline-variant rounded-full mx-auto mb-4 shrink-0"></div>
        <div class="flex items-center justify-between shrink-0 mb-4">
            <h3 class="font-headline-md text-headline-md text-on-surface">Pengaturan</h3>
            <button onclick="closeGlobalSettingsModal()" class="w-8 h-8 rounded-full bg-surface-container-high flex items-center justify-center">
                <span class="material-symbols-outlined text-[18px]">close</span>
            </button>
        </div>
        <div class="overflow-y-auto flex-1 flex flex-col gap-2 no-scrollbar">
            <button class="w-full flex items-center justify-between p-4 rounded-xl hover:bg-surface-container-low transition-colors text-left border border-transparent">
                <div class="flex items-center gap-3">
                    <span class="material-symbols-outlined text-outline">person</span>
                    <span class="font-title-sm text-on-surface">Informasi Akun</span>
                </div>
                <span class="material-symbols-outlined text-outline">chevron_right</span>
            </button>
            <button class="w-full flex items-center justify-between p-4 rounded-xl hover:bg-surface-container-low transition-colors text-left border border-transparent">
                <div class="flex items-center gap-3">
                    <span class="material-symbols-outlined text-outline">lock</span>
                    <span class="font-title-sm text-on-surface">Keamanan & Sandi</span>
                </div>
                <span class="material-symbols-outlined text-outline">chevron_right</span>
            </button>
            <div class="w-full h-px bg-surface-variant my-2"></div>
            <button class="w-full flex items-center justify-between p-4 rounded-xl hover:bg-surface-container-low transition-colors text-left border border-transparent">
                <div class="flex items-center gap-3">
                    <span class="material-symbols-outlined text-outline">help</span>
                    <span class="font-title-sm text-on-surface">Pusat Bantuan</span>
                </div>
                <span class="material-symbols-outlined text-outline">chevron_right</span>
            </button>
            <button class="w-full flex items-center justify-between p-4 rounded-xl hover:bg-surface-container-low transition-colors text-left border border-transparent">
                <div class="flex items-center gap-3">
                    <span class="material-symbols-outlined text-outline">info</span>
                    <span class="font-title-sm text-on-surface">Tentang Aplikasi</span>
                </div>
                <span class="material-symbols-outlined text-outline">chevron_right</span>
            </button>
        </div>
    </div>
</div>
"""

if 'id="global-notifications-modal"' not in content:
    content = content.replace('</body>', f'{modals_html}\n</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Update App.js
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

app_modals_js = """
// --- Notifications & Settings Modals ---
window.openGlobalNotificationsModal = () => {
    const modal = document.querySelector('#global-notifications-modal');
    const backdrop = document.querySelector('#global-notifications-backdrop');
    const content = document.querySelector('#global-notifications-content');
    
    if (modal && backdrop && content) {
        modal.classList.remove('hidden');
        void modal.offsetWidth;
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('translate-y-full');
    }
};

window.closeGlobalNotificationsModal = () => {
    const modal = document.querySelector('#global-notifications-modal');
    const backdrop = document.querySelector('#global-notifications-backdrop');
    const content = document.querySelector('#global-notifications-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.add('translate-y-full');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};

window.openGlobalSettingsModal = () => {
    const modal = document.querySelector('#global-settings-modal');
    const backdrop = document.querySelector('#global-settings-backdrop');
    const content = document.querySelector('#global-settings-content');
    
    if (modal && backdrop && content) {
        modal.classList.remove('hidden');
        void modal.offsetWidth;
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('translate-y-full');
    }
};

window.closeGlobalSettingsModal = () => {
    const modal = document.querySelector('#global-settings-modal');
    const backdrop = document.querySelector('#global-settings-backdrop');
    const content = document.querySelector('#global-settings-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.add('translate-y-full');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};
"""

if 'openGlobalNotificationsModal' not in app_js:
    app_js += f'\n{app_modals_js}'
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(app_js)

print("Modals added and scripts updated.")
