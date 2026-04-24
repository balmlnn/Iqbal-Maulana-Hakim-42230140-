import re

with open('app.js', 'r', encoding='utf-8') as f:
    content = f.read()

chat_logic_pattern = r"""    if \(page === 'chat_petugas'\) \{.*?// Quick Replies"""
chat_logic_replacement = """    if (page === 'chat_petugas') {
        const input = appContainer.querySelector('input[type="text"]');
        const sendBtn = appContainer.querySelector('button:has(span:contains("send"))');
        const chatCanvas = appContainer.querySelector('main.overflow-y-auto');
        const imageUpload = appContainer.querySelector('#chat-image-upload');
        
        const appendUserMsg = (text, isImg = false, imgSrc = '') => {
            const time = new Date().toLocaleTimeString('id-ID', {hour: '2-digit', minute:'2-digit'});
            let contentHtml = isImg 
                ? `<img src="${imgSrc}" class="w-48 rounded-lg object-cover border border-primary-container/30">` 
                : text;

            const html = `<div class="flex gap-3 max-w-[85%] self-end">
                <div class="flex flex-col gap-1 items-end">
                <span class="font-label-caps text-[11px] text-outline mr-1">${time}</span>
                <div class="bg-primary-container text-on-primary font-body-sm text-body-sm p-3 rounded-2xl rounded-br-sm shadow-md">${contentHtml}</div>
                </div></div>`;
            chatCanvas.insertAdjacentHTML('beforeend', html);
            chatCanvas.scrollTop = chatCanvas.scrollHeight;
            state.chatHistory.push({sender: 'user', time, text: isImg ? '[Gambar]' : text});
            saveState();

            // AI Simulation Auto reply
            setTimeout(() => {
                let reply = "Halo Kak! Kami adalah asisten AI SampahCuan. Ada yang bisa kami bantu seputar layanan daur ulang atau aplikasi?";
                
                if (isImg) {
                    reply = "Wah, foto sampahnya terlihat bagus dan sudah terpilah dengan baik! Petugas kami akan segera menjemput ke lokasi Anda sesuai jadwal.";
                } else {
                    const t = text.toLowerCase();
                    if(t.includes('jadwal') || t.includes('kapan')) {
                        reply = "Jadwal pengambilan rutin kami dilakukan 1 kali setiap bulan. Kakak bisa mengecek detail hari dan jamnya di menu 'Jadwal' ya!";
                    } else if(t.includes('harga') || t.includes('berapa')) {
                        reply = `Tentu! Harga pasar saat ini: Plastik ${formatRupiah(state.prices.plastic)}/kg, Kertas ${formatRupiah(state.prices.paper)}/kg, dan Logam ${formatRupiah(state.prices.metal)}/kg. Harga ini bisa berubah sewaktu-waktu.`;
                    } else if(t.includes('lokasi') || t.includes('dimana')) {
                        reply = "Anda tidak perlu repot datang ke lokasi kami! Petugas SampahCuan yang akan datang langsung menjemput sampah ke alamat rumah Anda sesuai jadwal yang tertera.";
                    } else if(t.includes('poin') || t.includes('tukar')) {
                        reply = "Poin yang Anda kumpulkan bisa ditukar menjadi uang tunai (minimal 100 poin). Kakak bisa mencairkannya ke DANA, GoPay, atau Rekening Bank di menu Saldo.";
                    } else if(t.includes('halo') || t.includes('hai') || t.includes('pagi') || t.includes('siang')) {
                        reply = "Halo Sobat Eco! Asisten AI SampahCuan siap membantu Anda membuat lingkungan lebih bersih dan dompet lebih tebal. 😊";
                    }
                }
                
                const time2 = new Date().toLocaleTimeString('id-ID', {hour: '2-digit', minute:'2-digit'});
                const replyHtml = `<div class="flex gap-3 max-w-[85%]">
                    <div class="w-8 h-8 rounded-full bg-surface-container-high overflow-hidden shrink-0 mt-auto"><img class="w-full h-full object-cover" src="assets/admin_avatar.png"></div>
                    <div class="flex flex-col gap-1">
                    <span class="font-label-caps text-[11px] text-outline ml-1">AI Asisten Dina • ${time2}</span>
                    <div class="bg-surface-container-highest text-on-surface font-body-sm text-body-sm p-4 rounded-2xl rounded-bl-sm">${reply}</div>
                    </div></div>`;
                chatCanvas.insertAdjacentHTML('beforeend', replyHtml);
                chatCanvas.scrollTop = chatCanvas.scrollHeight;
                state.chatHistory.push({sender: 'admin', time: time2, text: reply});
                saveState();
            }, 1200);
        };

        if(sendBtn && input) {
            sendBtn.addEventListener('click', () => {
                if(input.value.trim()) {
                    appendUserMsg(input.value.trim());
                    input.value = '';
                }
            });
            input.addEventListener('keypress', (e) => {
                if(e.key === 'Enter') sendBtn.click();
            });
        }
        
        if (imageUpload) {
            imageUpload.addEventListener('change', (e) => {
                const file = e.target.files[0];
                if (file) {
                    const reader = new FileReader();
                    reader.onload = (e) => {
                        appendUserMsg('', true, e.target.result);
                    };
                    reader.readAsDataURL(file);
                }
            });
        }

        // Quick Replies"""

# Note: re.DOTALL ensures .* matches newlines
content = re.sub(chat_logic_pattern, chat_logic_replacement, content, flags=re.DOTALL)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated chat logic.")
