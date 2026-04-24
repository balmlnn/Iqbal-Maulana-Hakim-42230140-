modal_html = """
<!-- Withdrawal Modal -->
<div id="withdrawal-modal" class="fixed inset-0 z-[100] flex items-end justify-center hidden">
    <!-- Backdrop -->
    <div id="withdrawal-backdrop" class="absolute inset-0 bg-on-background/40 opacity-0 transition-opacity duration-300"></div>
    
    <!-- Modal Content -->
    <div id="withdrawal-content" class="bg-surface-container-lowest w-full max-w-md rounded-t-3xl p-lg relative z-10 transform translate-y-full transition-transform duration-300 flex flex-col gap-md">
        <div class="w-12 h-1 bg-outline-variant rounded-full mx-auto mb-sm"></div>
        <h3 class="font-headline-md text-headline-md text-on-surface">Pilih Metode Penarikan</h3>
        
        <div class="flex flex-col gap-sm mt-sm">
            <button class="w-full flex items-center justify-between p-md rounded-xl border border-surface-variant hover:bg-surface-container-low transition-colors text-left" onclick="processWithdrawal('DANA')">
                <div class="flex items-center gap-sm">
                    <div class="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center text-blue-600 font-bold">D</div>
                    <div>
                        <p class="font-title-sm text-on-surface">DANA</p>
                        <p class="font-body-sm text-on-surface-variant text-[12px]">Penarikan instan</p>
                    </div>
                </div>
                <span class="material-symbols-outlined text-on-surface-variant">chevron_right</span>
            </button>
            <button class="w-full flex items-center justify-between p-md rounded-xl border border-surface-variant hover:bg-surface-container-low transition-colors text-left" onclick="processWithdrawal('GoPay')">
                <div class="flex items-center gap-sm">
                    <div class="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center text-green-600 font-bold">G</div>
                    <div>
                        <p class="font-title-sm text-on-surface">GoPay</p>
                        <p class="font-body-sm text-on-surface-variant text-[12px]">Penarikan instan</p>
                    </div>
                </div>
                <span class="material-symbols-outlined text-on-surface-variant">chevron_right</span>
            </button>
            <button class="w-full flex items-center justify-between p-md rounded-xl border border-surface-variant hover:bg-surface-container-low transition-colors text-left" onclick="processWithdrawal('Transfer Bank')">
                <div class="flex items-center gap-sm">
                    <div class="w-10 h-10 bg-orange-100 rounded-full flex items-center justify-center text-orange-600 font-bold">
                        <span class="material-symbols-outlined text-[20px]">account_balance</span>
                    </div>
                    <div>
                        <p class="font-title-sm text-on-surface">Transfer Bank</p>
                        <p class="font-body-sm text-on-surface-variant text-[12px]">BCA, Mandiri, BNI, BRI</p>
                    </div>
                </div>
                <span class="material-symbols-outlined text-on-surface-variant">chevron_right</span>
            </button>
        </div>
    </div>
</div>
"""

with open('saldo_wallet/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

if 'id="withdrawal-modal"' not in content:
    content = content.replace('</main>', f'</main>\n{modal_html}')
    with open('saldo_wallet/code.html', 'w', encoding='utf-8') as f:
        f.write(content)

print("Modal added to saldo_wallet.")
