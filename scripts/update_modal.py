import re

new_modal_html = """
<!-- Withdrawal Modal -->
<div id="withdrawal-modal" class="fixed inset-0 z-[100] flex items-end justify-center hidden">
    <!-- Backdrop -->
    <div id="withdrawal-backdrop" class="absolute inset-0 bg-on-background/40 opacity-0 transition-opacity duration-300"></div>
    
    <!-- Modal Content -->
    <div id="withdrawal-content" class="bg-surface-container-lowest w-full max-w-md rounded-t-3xl p-lg relative z-10 transform translate-y-full transition-transform duration-300 flex flex-col gap-md max-h-[85vh] overflow-hidden flex-shrink-0">
        <div class="w-12 h-1 bg-outline-variant rounded-full mx-auto mb-sm shrink-0"></div>
        
        <!-- Step 1: Select Method -->
        <div id="withdraw-step-1" class="flex flex-col gap-md transition-all duration-300 w-full">
            <h3 class="font-headline-md text-headline-md text-on-surface">Pilih Metode Penarikan</h3>
            <div class="flex flex-col gap-sm mt-sm overflow-y-auto pb-4">
                <button class="w-full flex items-center justify-between p-md rounded-xl border border-surface-variant hover:bg-surface-container-low transition-colors text-left" onclick="selectWithdrawalMethod('DANA')">
                    <div class="flex items-center gap-sm">
                        <div class="w-10 h-10 rounded-full flex items-center justify-center p-1 border border-surface-variant bg-white">
                            <img src="https://upload.wikimedia.org/wikipedia/commons/7/72/Logo_dana_blue.svg" alt="DANA" class="w-full object-contain">
                        </div>
                        <div>
                            <p class="font-title-sm text-on-surface">DANA</p>
                            <p class="font-body-sm text-on-surface-variant text-[12px]">Penarikan instan</p>
                        </div>
                    </div>
                    <span class="material-symbols-outlined text-on-surface-variant">chevron_right</span>
                </button>
                <button class="w-full flex items-center justify-between p-md rounded-xl border border-surface-variant hover:bg-surface-container-low transition-colors text-left" onclick="selectWithdrawalMethod('GoPay')">
                    <div class="flex items-center gap-sm">
                        <div class="w-10 h-10 rounded-full flex items-center justify-center p-1 border border-surface-variant bg-white">
                            <img src="https://upload.wikimedia.org/wikipedia/commons/8/86/Gopay_logo.svg" alt="GoPay" class="w-full object-contain">
                        </div>
                        <div>
                            <p class="font-title-sm text-on-surface">GoPay</p>
                            <p class="font-body-sm text-on-surface-variant text-[12px]">Penarikan instan</p>
                        </div>
                    </div>
                    <span class="material-symbols-outlined text-on-surface-variant">chevron_right</span>
                </button>
                <button class="w-full flex items-center justify-between p-md rounded-xl border border-surface-variant hover:bg-surface-container-low transition-colors text-left" onclick="selectWithdrawalMethod('Transfer Bank')">
                    <div class="flex items-center gap-sm">
                        <div class="w-10 h-10 bg-orange-100 rounded-full flex items-center justify-center text-orange-600 font-bold border border-orange-200">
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

        <!-- Step 2: Input Amount -->
        <div id="withdraw-step-2" class="flex flex-col gap-md transition-all duration-300 w-full hidden">
            <div class="flex items-center gap-2">
                <button onclick="backToWithdrawStep1()" class="w-8 h-8 flex items-center justify-center rounded-full hover:bg-surface-container-high transition-colors">
                    <span class="material-symbols-outlined text-on-surface">arrow_back</span>
                </button>
                <h3 class="font-headline-md text-headline-md text-on-surface" id="withdraw-method-title">Penarikan</h3>
            </div>
            
            <div class="flex flex-col gap-sm mt-sm">
                <label class="font-title-sm text-title-sm text-on-background">Nominal Penarikan</label>
                <div class="relative">
                    <span class="absolute left-md top-1/2 -translate-y-1/2 text-on-surface-variant font-title-sm">Rp</span>
                    <input type="number" id="withdraw-amount-input" class="w-full bg-surface-container-lowest border border-outline-variant rounded-lg pl-12 pr-md py-4 font-body-md text-body-md text-on-background focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-colors h-[56px]" placeholder="0">
                </div>
                <p class="font-body-sm text-[12px] text-on-surface-variant mt-1" id="withdraw-balance-info">Saldo tersedia: Rp 0</p>
            </div>
            
            <button onclick="confirmWithdrawal()" class="w-full h-[56px] mt-4 bg-primary-container text-on-primary rounded-lg font-title-sm text-title-sm flex items-center justify-center transition-transform active:scale-95 shadow-md">
                Konfirmasi Penarikan
            </button>
        </div>
    </div>
</div>
"""

with open('saldo_wallet/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace existing modal if exists
if '<!-- Withdrawal Modal -->' in content:
    content = re.sub(r'<!-- Withdrawal Modal -->.*?</div>\s*</div>\s*</div>', new_modal_html, content, flags=re.DOTALL)
else:
    content = content.replace('</main>', f'</main>\n{new_modal_html}')

with open('saldo_wallet/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated modal in saldo_wallet.")
