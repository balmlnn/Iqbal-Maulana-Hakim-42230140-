import re

# 1. Read profil_ranking_horizontal_ranking
with open('profil_ranking_horizontal_ranking/code.html', 'r', encoding='utf-8') as f:
    profil_content = f.read()

# Extract Edukasi Sampah section
edukasi_pattern = r'<!-- Edukasi Sampah -->\s*<section class="space-y-sm">.*?</section>'
edukasi_match = re.search(edukasi_pattern, profil_content, flags=re.DOTALL)

if edukasi_match:
    edukasi_html = edukasi_match.group(0)
    
    # Remove from profil
    new_profil_content = profil_content.replace(edukasi_html, '')
    with open('profil_ranking_horizontal_ranking/code.html', 'w', encoding='utf-8') as f:
        f.write(new_profil_content)
        
    # Read home_dashboard
    with open('home_dashboard/code.html', 'r', encoding='utf-8') as f:
        home_content = f.read()
        
    # Modify edukasi cards to trigger a modal
    edukasi_html_modified = edukasi_html.replace(
        '<div class="bg-white rounded-xl shadow-[0_4px_20px_rgba(45,90,39,0.08)] border border-inverse-on-surface overflow-hidden flex flex-col group cursor-pointer hover:bg-surface-container-low transition-colors">',
        '<div class="bg-white rounded-xl shadow-[0_4px_20px_rgba(45,90,39,0.08)] border border-inverse-on-surface overflow-hidden flex flex-col group cursor-pointer hover:bg-surface-container-low transition-colors" onclick="openEducationModal(this)">'
    )
    
    # We will add it before </main> in home_dashboard
    if '<!-- Edukasi Sampah -->' not in home_content:
        # Define the modal HTML
        modal_html = """
<!-- Education Full Modal -->
<div id="education-modal" class="fixed inset-0 z-[100] flex items-end justify-center hidden">
    <!-- Backdrop -->
    <div id="education-backdrop" class="absolute inset-0 bg-on-background/40 opacity-0 transition-opacity duration-300" onclick="closeEducationModal()"></div>
    
    <!-- Modal Content -->
    <div id="education-content" class="bg-surface-container-lowest w-full max-w-md rounded-t-3xl p-lg relative z-10 transform translate-y-full transition-transform duration-300 flex flex-col gap-md max-h-[85vh] overflow-hidden flex-shrink-0">
        <div class="w-12 h-1 bg-outline-variant rounded-full mx-auto mb-sm shrink-0"></div>
        <div class="flex items-center justify-between shrink-0 mb-xs">
            <h3 class="font-headline-md text-headline-md text-on-surface" id="edu-modal-title">Edukasi</h3>
            <button onclick="closeEducationModal()" class="w-8 h-8 rounded-full bg-surface-container-high flex items-center justify-center">
                <span class="material-symbols-outlined text-[18px]">close</span>
            </button>
        </div>
        
        <div class="overflow-y-auto flex-1 pb-4 no-scrollbar">
            <img id="edu-modal-img" src="" alt="Education Image" class="w-full h-48 object-cover rounded-xl mb-4" />
            <div id="edu-modal-body" class="font-body-md text-on-surface-variant space-y-4">
                <!-- Content injected here -->
            </div>
        </div>
    </div>
</div>
"""
        home_content = home_content.replace('</main>', f'{edukasi_html_modified}\n</main>\n{modal_html}')
        
        with open('home_dashboard/code.html', 'w', encoding='utf-8') as f:
            f.write(home_content)
        print("Successfully moved Edukasi to home_dashboard and added modal.")
else:
    print("Edukasi Sampah section not found in profil_ranking_horizontal_ranking/code.html")
