import os
import re

directories = [
    "login_screen",
    "home_dashboard",
    "setor_sampah",
    "jadwal_pengambilan",
    "chat_petugas",
    "riwayat_transaksi",
    "saldo_wallet",
    "tukar_poin_ke_uang",
    "profil_ranking_horizontal_ranking"
]

base_head = """
<head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>SampahCuan App</title>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet"/>
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
    <script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    "colors": {
                        "inverse-primary": "#a1d494",
                        "tertiary-fixed-dim": "#ffb4a9",
                        "on-background": "#1a1c1e",
                        "surface-container-low": "#f3f3f6",
                        "on-secondary-fixed-variant": "#005313",
                        "tertiary-container": "#a50007",
                        "on-error": "#ffffff",
                        "surface": "#f9f9fc",
                        "background": "#f9f9fc",
                        "secondary-container": "#91f78e",
                        "surface-variant": "#e2e2e5",
                        "secondary-fixed": "#94f990",
                        "on-tertiary-container": "#ffaea3",
                        "surface-container-high": "#e8e8ea",
                        "on-secondary": "#ffffff",
                        "surface-dim": "#dadadc",
                        "on-secondary-fixed": "#002204",
                        "on-primary-fixed-variant": "#23501e",
                        "surface-tint": "#3b6934",
                        "primary-fixed": "#bcf0ae",
                        "surface-container-lowest": "#ffffff",
                        "on-tertiary-fixed-variant": "#930005",
                        "surface-container-highest": "#e2e2e5",
                        "on-tertiary-fixed": "#410001",
                        "on-error-container": "#93000a",
                        "tertiary-fixed": "#ffdad5",
                        "on-surface-variant": "#42493e",
                        "tertiary": "#790003",
                        "surface-bright": "#f9f9fc",
                        "on-surface": "#1a1c1e",
                        "outline-variant": "#c2c9bb",
                        "on-primary-container": "#9dd090",
                        "primary-fixed-dim": "#a1d494",
                        "secondary": "#006e1c",
                        "on-primary": "#ffffff",
                        "error": "#ba1a1a",
                        "primary-container": "#2d5a27",
                        "inverse-surface": "#2f3133",
                        "outline": "#72796e",
                        "on-secondary-container": "#00731e",
                        "surface-container": "#eeeef0",
                        "inverse-on-surface": "#f0f0f3",
                        "error-container": "#ffdad6",
                        "primary": "#154212",
                        "on-primary-fixed": "#002201",
                        "secondary-fixed-dim": "#78dc77",
                        "on-tertiary": "#ffffff"
                    },
                    "borderRadius": {
                        "DEFAULT": "0.25rem",
                        "lg": "0.5rem",
                        "xl": "0.75rem",
                        "full": "9999px"
                    },
                    "spacing": {
                        "md": "16px",
                        "xs": "4px",
                        "container-padding": "20px",
                        "sm": "8px",
                        "stack-gap": "12px",
                        "unit": "4px",
                        "lg": "24px",
                        "xl": "32px"
                    },
                    "fontFamily": {
                        "body-md": ["Manrope"],
                        "body-sm": ["Manrope"],
                        "display-lg": ["Manrope"],
                        "title-sm": ["Manrope"],
                        "headline-md": ["Manrope"],
                        "label-caps": ["Manrope"]
                    },
                    "fontSize": {
                        "body-md": ["16px", {"lineHeight": "24px", "fontWeight": "400"}],
                        "body-sm": ["14px", {"lineHeight": "20px", "fontWeight": "400"}],
                        "display-lg": ["32px", {"lineHeight": "40px", "letterSpacing": "-0.02em", "fontWeight": "700"}],
                        "title-sm": ["18px", {"lineHeight": "24px", "fontWeight": "600"}],
                        "headline-md": ["24px", {"lineHeight": "32px", "letterSpacing": "-0.01em", "fontWeight": "600"}],
                        "label-caps": ["12px", {"lineHeight": "16px", "letterSpacing": "0.05em", "fontWeight": "700"}]
                    }
                }
            }
        }
    </script>
    <style>
        body { font-family: 'Manrope', sans-serif; }
        .material-symbols-outlined { font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24; }
        .icon-fill { font-variation-settings: 'FILL' 1; }
        .glass-edge { box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.2), 0 4px 20px rgba(45, 90, 39, 0.08); }
        .no-scrollbar::-webkit-scrollbar { display: none; }
        .no-scrollbar { -ms-overflow-style: none; scrollbar-width: none; }
    </style>
</head>
"""

global_nav = """
    <!-- Global Bottom Navigation -->
    <nav id="global-bottom-nav" class="bg-white dark:bg-zinc-950 fixed bottom-0 w-full rounded-t-3xl border-t border-zinc-100 dark:border-zinc-800 shadow-[0_-4px_24px_rgba(45,90,39,0.06)] z-[60] flex justify-between items-center px-6 pt-3 pb-6 md:hidden transition-transform duration-300">
        <button class="nav-item flex flex-col items-center justify-center text-zinc-400 font-medium hover:text-green-700 transition-all active:scale-90 duration-150 w-16 group" data-page="home_dashboard">
            <div class="w-8 h-8 rounded-full flex items-center justify-center mb-1 group-hover:bg-zinc-100 transition-colors nav-icon-container">
                <span class="material-symbols-outlined text-[24px]">home</span>
            </div>
            <span class="font-['Manrope'] text-[10px] font-bold tracking-tight">Beranda</span>
        </button>
        <button class="nav-item flex flex-col items-center justify-center text-zinc-400 font-medium hover:text-green-700 transition-all active:scale-90 duration-150 w-16 group" data-page="jadwal_pengambilan">
            <div class="w-8 h-8 rounded-full flex items-center justify-center mb-1 group-hover:bg-zinc-100 transition-colors nav-icon-container">
                <span class="material-symbols-outlined text-[24px]">calendar_month</span>
            </div>
            <span class="font-['Manrope'] text-[10px] font-bold tracking-tight">Jadwal</span>
        </button>
        <button class="nav-item flex flex-col items-center justify-center text-zinc-400 font-medium hover:text-green-700 transition-all active:scale-90 duration-150 w-16 group" data-page="setor_sampah">
            <div class="w-8 h-8 rounded-full flex items-center justify-center mb-1 group-hover:bg-zinc-100 transition-colors nav-icon-container">
                <span class="material-symbols-outlined text-[24px]">recycling</span>
            </div>
            <span class="font-['Manrope'] text-[10px] font-bold tracking-tight">Setor</span>
        </button>
        <button class="nav-item flex flex-col items-center justify-center text-zinc-400 font-medium hover:text-green-700 transition-all active:scale-90 duration-150 w-16 group" data-page="riwayat_transaksi">
            <div class="w-8 h-8 rounded-full flex items-center justify-center mb-1 group-hover:bg-zinc-100 transition-colors nav-icon-container">
                <span class="material-symbols-outlined text-[24px]">history</span>
            </div>
            <span class="font-['Manrope'] text-[10px] font-bold tracking-tight">Riwayat</span>
        </button>
        <button class="nav-item flex flex-col items-center justify-center text-zinc-400 font-medium hover:text-green-700 transition-all active:scale-90 duration-150 w-16 group" data-page="profil_ranking_horizontal_ranking">
            <div class="w-8 h-8 rounded-full flex items-center justify-center mb-1 group-hover:bg-zinc-100 transition-colors nav-icon-container">
                <span class="material-symbols-outlined text-[24px]">person</span>
            </div>
            <span class="font-['Manrope'] text-[10px] font-bold tracking-tight">Profil</span>
        </button>
    </nav>
"""

templates = []

for d in directories:
    file_path = os.path.join(d, "code.html")
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            
            # Extract content between <body ...> and </body>
            match = re.search(r'<body[^>]*>(.*)</body>', content, re.DOTALL | re.IGNORECASE)
            if match:
                body_content = match.group(1)
                
                # Strip out existing navigation bars to avoid duplicates and conflicts
                body_content = re.sub(r'<nav[^>]*>.*?</nav>', '', body_content, flags=re.DOTALL)
                
                # Strip out script tags
                body_content = re.sub(r'<script.*?</script>', '', body_content, flags=re.DOTALL)
                
                templates.append(f'<template id="tpl-{d}">\n{body_content}\n</template>')

html_content = f"""<!DOCTYPE html>
<html lang="id">
{base_head}
<body class="bg-background text-on-background min-h-screen">
    
    <div id="app" class="pb-24"></div>

    {global_nav}

    <div id="templates" style="display:none;">
        {''.join(templates)}
    </div>

    <!-- Global Toast Container for Notifications -->
    <div id="toast-container" class="fixed top-4 left-1/2 -translate-x-1/2 z-[100] flex flex-col gap-2 w-full max-w-sm px-4"></div>

    <script src="app.js"></script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("index.html built successfully with global navigation.")
