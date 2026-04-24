import re

with open('profil_ranking_horizontal_ranking/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace trophy span with interactive button
trophy_pattern = r'<div class="flex items-center justify-between px-xs">\s*<h3 class="font-title-sm text-title-sm text-on-surface" style="">Ranking Warga Paling Aktif</h3>\s*<span class="material-symbols-outlined text-outline".*?trophy</span>\s*</div>'
new_trophy = """<div class="flex items-center justify-between px-xs">
<h3 class="font-title-sm text-title-sm text-on-surface" style="">Ranking Warga Paling Aktif</h3>
<button onclick="openTop10Modal()" class="w-10 h-10 flex items-center justify-center rounded-full bg-yellow-100 text-yellow-600 hover:bg-yellow-200 transition-colors shadow-sm border border-yellow-200 active:scale-95">
    <span class="material-symbols-outlined" data-icon="trophy" style='font-variation-settings: "FILL" 1;'>trophy</span>
</button>
</div>"""

content = re.sub(trophy_pattern, new_trophy, content, flags=re.DOTALL)

# Add Top 10 Modal HTML before closing main
modal_html = """
<!-- Top 10 Leaderboard Modal -->
<div id="top10-modal" class="fixed inset-0 z-[100] flex items-end justify-center hidden">
    <!-- Backdrop -->
    <div id="top10-backdrop" class="absolute inset-0 bg-on-background/60 opacity-0 transition-opacity duration-300 backdrop-blur-sm" onclick="closeTop10Modal()"></div>
    
    <!-- Modal Content -->
    <div id="top10-content" class="bg-surface-container-lowest w-full max-w-md rounded-t-[32px] relative z-10 transform translate-y-full transition-transform duration-300 flex flex-col max-h-[90vh] overflow-hidden shadow-2xl">
        <!-- Header -->
        <div class="p-lg pb-sm border-b border-surface-variant/50 relative bg-gradient-to-br from-primary-container to-primary text-on-primary">
            <div class="w-12 h-1 bg-white/30 rounded-full mx-auto absolute top-3 left-1/2 -translate-x-1/2"></div>
            <div class="flex flex-col items-center justify-center mt-6">
                <div class="relative mb-2">
                    <div class="w-16 h-16 bg-gradient-to-br from-yellow-200 to-yellow-500 rounded-full flex items-center justify-center shadow-lg border-2 border-yellow-100 z-10 relative">
                        <span class="material-symbols-outlined text-yellow-900 text-4xl" style='font-variation-settings: "FILL" 1;'>social_leaderboard</span>
                    </div>
                    <div class="absolute inset-0 bg-yellow-400 blur-xl opacity-50 rounded-full"></div>
                </div>
                <h3 class="font-display-lg text-[24px] font-extrabold text-white text-center tracking-tight">Top 10 Pejuang Cuan</h3>
                <p class="font-body-sm text-primary-fixed-dim text-center opacity-90">Berdasarkan total kilogram sampah disetor</p>
            </div>
            <button onclick="closeTop10Modal()" class="absolute top-5 right-5 w-8 h-8 rounded-full bg-white/10 flex items-center justify-center hover:bg-white/20 transition-colors border border-white/20">
                <span class="material-symbols-outlined text-white text-[20px]">close</span>
            </button>
        </div>
        
        <!-- List Container -->
        <div class="overflow-y-auto flex-1 p-md flex flex-col gap-xs bg-surface" id="top10-list-container">
            <!-- Dynamic List Injected Here -->
        </div>
    </div>
</div>
"""

if 'id="top10-modal"' not in content:
    content = content.replace('</main>', f'{modal_html}\n</main>')

with open('profil_ranking_horizontal_ranking/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added top 10 modal HTML.")
