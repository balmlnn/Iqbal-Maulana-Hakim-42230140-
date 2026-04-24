import re

with open('riwayat_transaksi/code.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add ID to filters
filters_pattern = r'<section class="mb-lg overflow-x-auto pb-2 scrollbar-hide">.*?<div class="flex gap-sm w-max">.*?</div>\s*</section>'
new_filters = """<section class="mb-lg overflow-x-auto pb-2 scrollbar-hide">
<div class="flex gap-sm w-max" id="transaction-filters">
<button data-filter="all" class="px-md py-sm rounded-full bg-primary-container text-on-primary font-title-sm text-title-sm shadow-[0_4px_12px_rgba(45,90,39,0.15)] transition-transform active:scale-95">Semua</button>
<button data-filter="income" class="px-md py-sm rounded-full bg-surface-container-high text-on-surface-variant font-title-sm text-title-sm hover:bg-surface-variant transition-colors active:scale-95">Masuk</button>
<button data-filter="expense" class="px-md py-sm rounded-full bg-surface-container-high text-on-surface-variant font-title-sm text-title-sm hover:bg-surface-variant transition-colors active:scale-95">Keluar</button>
</div>
</section>"""
content = re.sub(filters_pattern, new_filters, content, flags=re.DOTALL)

# Empty the transaction list and give it an ID
list_pattern = r'<section class="flex flex-col gap-stack-gap">.*?</section>'
new_list = '<section id="transaction-list-container" class="flex flex-col gap-stack-gap"></section>'
content = re.sub(list_pattern, new_list, content, flags=re.DOTALL)

with open('riwayat_transaksi/code.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated riwayat_transaksi HTML.")
