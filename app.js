// app.js

// --- State Management ---
const initialState = {
    user: {
        name: "Anton",
        email: "",
        balance: 125000,
        points: 500,
        totalWaste: 45,
    },
    prices: {
        plastic: 3000,
        paper: 2000,
        metal: 5000
    },
    transactions: [
        { id: 1, type: "income", title: "Setor Plastik 5kg", date: "Hari Ini, 09:45 WIB", amount: 15000, icon: "recycling", colorClass: "text-secondary", bgClass: "bg-secondary-container/30 text-primary-container" },
        { id: 2, type: "expense", title: "Penarikan Saldo", date: "Hari Ini, 08:12 WIB", amount: 50000, icon: "account_balance_wallet", colorClass: "text-error", bgClass: "bg-error-container/30 text-error" }
    ],
    chatHistory: [
        { sender: 'admin', time: '09:41', text: 'Halo Sobat Eco! Ada yang bisa kami bantu terkait penjemputan atau penyetoran sampah hari ini?' }
    ],
    isAuthenticated: false
};

let state = JSON.parse(localStorage.getItem('sampahCuanState')) || initialState;

function saveState() {
    localStorage.setItem('sampahCuanState', JSON.stringify(state));
}

function formatRupiah(number) {
    return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(number);
}

// --- Routing & Rendering ---
const appContainer = document.getElementById('app');

function navigate(page) {
    // Check auth
    if (!state.isAuthenticated && page !== 'login_screen') {
        page = 'login_screen';
    }

    const template = document.getElementById(`tpl-${page}`);
    if (!template) {
        console.error(`Template ${page} not found`);
        return;
    }

    appContainer.innerHTML = template.innerHTML;
    window.scrollTo(0, 0);
    
    // Bind specific logic after rendering
    bindEvents(page);
    bindData(page);
    setupBottomNavigation(page);
}

function showToast(message) {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = 'bg-primary-container text-white px-4 py-3 rounded-lg shadow-lg transform transition-all duration-300 translate-y-0 opacity-100 flex items-center justify-between';
    toast.innerHTML = `<span class="font-body-sm">${message}</span><button onclick="this.parentElement.remove()" class="material-symbols-outlined text-[18px]">close</button>`;
    container.appendChild(toast);
    setTimeout(() => {
        toast.classList.add('opacity-0', '-translate-y-4');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// --- Event Binding ---
function bindEvents(page) {
    // Global back button
    const backBtns = appContainer.querySelectorAll('button:has(span:contains("arrow_back"))');
    backBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            navigate('home_dashboard');
        });
    });

    if (page === 'login_screen') {
        const form = appContainer.querySelector('form');
        if(form) {
            form.addEventListener('submit', (e) => {
                e.preventDefault();
                const email = appContainer.querySelector('#email').value;
                if(email) state.user.email = email;
                state.isAuthenticated = true;
                saveState();
                navigate('home_dashboard');
            });
        }
    }

    if (page === 'home_dashboard') {
        // Find Tarik Saldo button
        const tarikBtn = appContainer.querySelector('button:contains("Tarik Saldo")');
        if(tarikBtn) tarikBtn.addEventListener('click', () => navigate('saldo_wallet'));

        // Riwayat
        const riwayatBtn = appContainer.querySelector('button:contains("Riwayat")');
        if(riwayatBtn) riwayatBtn.addEventListener('click', () => navigate('riwayat_transaksi'));

        // Jadwal Detail
        const jadwalDetail = appContainer.querySelector('button:contains("Lihat Detail")');
        if(jadwalDetail) jadwalDetail.addEventListener('click', () => navigate('jadwal_pengambilan'));
        
        // Chat FAB
        const chatFab = appContainer.querySelector('button[aria-label="Chat Petugas"]');
        if(chatFab) chatFab.addEventListener('click', () => navigate('chat_petugas'));
    }

    if (page === 'setor_sampah') {
        let selectedType = 'Plastik';
        const typeBtns = appContainer.querySelectorAll('section:nth-child(2) button');
        const weightInput = appContainer.querySelector('#weight');
        const estimationDisplay = appContainer.querySelector('.text-display-lg');
        
        const calculateEstimation = () => {
            const weight = parseFloat(weightInput.value) || 0;
            let price = 0;
            if (selectedType.toLowerCase() === 'plastik') price = state.prices.plastic;
            else if (selectedType.toLowerCase() === 'kertas') price = state.prices.paper;
            else if (selectedType.toLowerCase() === 'logam') price = state.prices.metal;
            
            if(estimationDisplay) estimationDisplay.textContent = formatRupiah(weight * price);
        };
        
        // Initial calculation on load
        calculateEstimation();

        typeBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                // Remove active styling from all
                typeBtns.forEach(b => {
                    b.className = "bg-surface-container-lowest text-on-surface-variant border border-outline-variant rounded-xl p-md flex flex-col items-center justify-center gap-sm hover:bg-surface-container-low transition-colors active:scale-95";
                    b.querySelector('.material-symbols-outlined').style.fontVariationSettings = '"FILL" 0';
                });
                // Add active styling
                btn.className = "bg-primary-container text-on-primary rounded-xl p-md flex flex-col items-center justify-center gap-sm glass-edge transition-transform active:scale-95";
                btn.querySelector('.material-symbols-outlined').style.fontVariationSettings = '"FILL" 1';
                
                selectedType = btn.querySelector('.font-body-sm').textContent;
                calculateEstimation();
            });
        });

        weightInput.addEventListener('input', calculateEstimation);

        const submitBtn = appContainer.querySelector('button:contains("Kirim Data")');
        if(submitBtn) {
            submitBtn.addEventListener('click', () => {
                const weight = parseFloat(weightInput.value) || 0;
                if(weight <= 0) return showToast("Masukkan berat yang valid!");
                
                let price = 0;
                if (selectedType.toLowerCase() === 'plastik') price = state.prices.plastic;
                else if (selectedType.toLowerCase() === 'kertas') price = state.prices.paper;
                else if (selectedType.toLowerCase() === 'logam') price = state.prices.metal;
                
                const earned = weight * price;
                const pointsEarned = Math.floor(weight * 10);
                
                state.user.balance += earned;
                state.user.points += pointsEarned;
                state.user.totalWaste += weight;
                
                state.transactions.unshift({
                    id: Date.now(),
                    type: "income",
                    title: `Setor ${selectedType} ${weight}kg`,
                    date: `Hari Ini, ${new Date().toLocaleTimeString('id-ID', {hour: '2-digit', minute:'2-digit'})} WIB`,
                    amount: earned,
                    icon: "recycling",
                    colorClass: "text-secondary",
                    bgClass: "bg-secondary-container/30 text-primary-container"
                });
                saveState();
                showToast(`Berhasil setor! +${formatRupiah(earned)} & +${pointsEarned} Poin`);
                setTimeout(() => navigate('home_dashboard'), 1500);
            });
        }
    }

    if (page === 'chat_petugas') {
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
                    reply = "Wah, foto sampahnya terlihat bagus dan sudah terpilah dengan baik! Petugas kami akan segera memproses penjemputan ke lokasi Anda sesuai jadwal.";
                } else {
                    const t = text.toLowerCase();
                    if(t.includes('jadwal') || t.includes('kapan') || t.includes('hari apa')) {
                        reply = "Jadwal pengambilan rutin kami dilakukan 1 kali setiap bulan. Kakak bisa mengecek detail hari dan jamnya di menu 'Jadwal' ya!";
                    } else if(t.includes('harga') || t.includes('berapa') || t.includes('pricelist')) {
                        reply = `Tentu! Harga pasar saat ini: Plastik ${formatRupiah(state.prices.plastic)}/kg, Kertas ${formatRupiah(state.prices.paper)}/kg, dan Logam ${formatRupiah(state.prices.metal)}/kg.`;
                    } else if(t.includes('lokasi') || t.includes('dimana') || t.includes('alamat')) {
                        reply = "Anda tidak perlu repot datang ke lokasi kami! Petugas SampahCuan yang akan datang langsung menjemput sampah ke alamat rumah Anda sesuai jadwal yang tertera.";
                    } else if(t.includes('poin') || t.includes('tukar') || t.includes('tarik') || t.includes('uang')) {
                        reply = "Poin yang Anda kumpulkan bisa ditukar menjadi uang tunai (minimal 100 poin). Kakak bisa mencairkannya ke DANA, GoPay, atau Rekening Bank di menu Saldo.";
                    } else if(t.includes('halo') || t.includes('hai') || t.includes('pagi') || t.includes('siang') || t.includes('sore') || t.includes('malam')) {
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

        // Quick Replies
        const quickReplies = appContainer.querySelectorAll('.overflow-x-auto button');
        quickReplies.forEach(btn => {
            btn.addEventListener('click', () => {
                appendUserMsg(btn.textContent.trim());
            });
        });
    }

    if (page === 'saldo_wallet') {
        const tukarBtn = appContainer.querySelector('button:has(span:contains("payments"))');
        if(tukarBtn) tukarBtn.addEventListener('click', () => navigate('tukar_poin_ke_uang'));
        
        const riwayatBtn = appContainer.querySelector('button:contains("Lihat Detail")');
        if(riwayatBtn) riwayatBtn.addEventListener('click', () => navigate('riwayat_transaksi'));

        // Modal Logic
        const tarikBtn = appContainer.querySelector('button:has(span:contains("account_balance_wallet"))');
        const modal = appContainer.querySelector('#withdrawal-modal');
        const backdrop = appContainer.querySelector('#withdrawal-backdrop');
        const content = appContainer.querySelector('#withdrawal-content');
        const step1 = appContainer.querySelector('#withdraw-step-1');
        const step2 = appContainer.querySelector('#withdraw-step-2');
        const methodTitle = appContainer.querySelector('#withdraw-method-title');
        const amountInput = appContainer.querySelector('#withdraw-amount-input');
        const balanceInfo = appContainer.querySelector('#withdraw-balance-info');

        let selectedMethod = '';

        if(tarikBtn && modal && backdrop && content) {
            tarikBtn.addEventListener('click', () => {
                if(step1 && step2) {
                    step1.classList.remove('hidden');
                    step2.classList.add('hidden');
                }
                modal.classList.remove('hidden');
                // Trigger reflow
                void modal.offsetWidth;
                backdrop.classList.remove('opacity-0');
                backdrop.classList.add('opacity-100');
                content.classList.remove('translate-y-full');
            });
            
            const closeModal = () => {
                backdrop.classList.remove('opacity-100');
                backdrop.classList.add('opacity-0');
                content.classList.add('translate-y-full');
                setTimeout(() => modal.classList.add('hidden'), 300);
            };

            backdrop.addEventListener('click', closeModal);

            window.selectWithdrawalMethod = (method) => {
                selectedMethod = method;
                if(methodTitle) methodTitle.textContent = `Tarik ke ${method}`;
                if(balanceInfo) balanceInfo.textContent = `Saldo tersedia: ${formatRupiah(state.user.balance)}`;
                if(amountInput) amountInput.value = '';
                
                if(step1 && step2) {
                    step1.classList.add('hidden');
                    step2.classList.remove('hidden');
                }
            };

            window.backToWithdrawStep1 = () => {
                if(step1 && step2) {
                    step2.classList.add('hidden');
                    step1.classList.remove('hidden');
                }
            };

            window.confirmWithdrawal = () => {
                const amountToWithdraw = parseFloat(amountInput.value) || 0;
                
                if(amountToWithdraw < 10000) return showToast("Minimal penarikan Rp 10.000");
                if(amountToWithdraw > state.user.balance) return showToast("Saldo tidak mencukupi!");
                
                closeModal();
                
                state.user.balance -= amountToWithdraw;
                
                state.transactions.unshift({
                    id: Date.now(),
                    type: "expense",
                    title: `Penarikan ke ${selectedMethod}`,
                    date: `Hari Ini, ${new Date().toLocaleTimeString('id-ID', {hour: '2-digit', minute:'2-digit'})} WIB`,
                    amount: amountToWithdraw,
                    icon: "account_balance_wallet",
                    colorClass: "text-error",
                    bgClass: "bg-error-container/30 text-error"
                });
                saveState();
                showToast(`Berhasil menarik ${formatRupiah(amountToWithdraw)} ke ${selectedMethod}`);
                setTimeout(() => bindData(page), 300);
            };
        }
    }

    if (page === 'tukar_poin_ke_uang') {
        const input = appContainer.querySelector('#pointsInput');
        const estDisplay = appContainer.querySelector('.text-headline-md');
        const chips = appContainer.querySelectorAll('button:contains("Poin")');
        
        const updateEst = () => {
            const val = parseInt(input.value) || 0;
            estDisplay.textContent = formatRupiah(val * 100);
        };
        if(input) input.addEventListener('input', updateEst);

        chips.forEach(chip => {
            chip.addEventListener('click', () => {
                input.value = chip.textContent.replace(/\D/g, '');
                updateEst();
            });
        });

        const confirmBtn = appContainer.querySelector('button:contains("Konfirmasi Penukaran")');
        if(confirmBtn) {
            confirmBtn.addEventListener('click', () => {
                const pts = parseInt(input.value) || 0;
                if(pts < 100) return showToast("Minimal 100 Poin!");
                if(pts > state.user.points) return showToast("Poin tidak cukup!");
                
                const money = pts * 100;
                state.user.points -= pts;
                state.user.balance += money;
                
                state.transactions.unshift({
                    id: Date.now(),
                    type: "income",
                    title: `Tukar ${pts} Poin`,
                    date: `Hari Ini, ${new Date().toLocaleTimeString('id-ID', {hour: '2-digit', minute:'2-digit'})} WIB`,
                    amount: money,
                    icon: "payments",
                    colorClass: "text-secondary",
                    bgClass: "bg-secondary-container/30 text-primary-container"
                });
                saveState();
                showToast(`Berhasil menukar ${pts} poin menjadi ${formatRupiah(money)}`);
                setTimeout(() => navigate('saldo_wallet'), 1500);
            });
        }
    }
    
    if (page === 'riwayat_transaksi') {
        let currentFilter = 'all';
        const filterBtns = appContainer.querySelectorAll('#transaction-filters button');
        const listContainer = appContainer.querySelector('#transaction-list-container');
        
        const renderTransactions = () => {
            if(!listContainer) return;
            listContainer.innerHTML = '';
            
            const filtered = state.transactions.filter(t => {
                if(currentFilter === 'all') return true;
                return t.type === currentFilter;
            });
            
            if(filtered.length === 0) {
                listContainer.innerHTML = '<p class="text-center text-on-surface-variant py-8 font-body-sm">Belum ada transaksi</p>';
                return;
            }
            
            const grouped = {};
            filtered.forEach(t => {
                const dateKey = t.date.split(',')[0].trim();
                if(!grouped[dateKey]) grouped[dateKey] = [];
                grouped[dateKey].push(t);
            });
            
            for (const [date, txs] of Object.entries(grouped)) {
                let groupHtml = `<div class="mb-2"><h2 class="font-label-caps text-label-caps text-outline uppercase mb-sm px-2">${date}</h2><div class="flex flex-col gap-sm">`;
                
                txs.forEach(t => {
                    const sign = t.type === 'income' ? '+' : '-';
                    groupHtml += `
                    <div class="bg-surface-container-lowest rounded-xl p-md flex items-center justify-between shadow-[0_4px_20px_rgba(45,90,39,0.04)] border border-surface-variant/50">
                        <div class="flex items-center gap-md">
                            <div class="w-12 h-12 rounded-full ${t.bgClass} flex items-center justify-center">
                                <span class="material-symbols-outlined" data-weight="fill" style='font-variation-settings: "FILL" 1;'>${t.icon}</span>
                            </div>
                            <div>
                                <h3 class="font-title-sm text-title-sm text-on-surface">${t.title}</h3>
                                <p class="font-body-sm text-[12px] text-on-surface-variant">${t.date}</p>
                            </div>
                        </div>
                        <div class="text-right">
                            <p class="font-title-sm text-title-sm ${t.colorClass}">${sign} ${formatRupiah(t.amount)}</p>
                        </div>
                    </div>`;
                });
                groupHtml += `</div></div>`;
                listContainer.insertAdjacentHTML('beforeend', groupHtml);
            }
        };

        if(filterBtns.length > 0) {
            filterBtns.forEach(btn => {
                btn.addEventListener('click', () => {
                    filterBtns.forEach(b => {
                        b.className = "px-md py-sm rounded-full bg-surface-container-high text-on-surface-variant font-title-sm text-title-sm hover:bg-surface-variant transition-colors active:scale-95";
                    });
                    btn.className = "px-md py-sm rounded-full bg-primary-container text-on-primary font-title-sm text-title-sm shadow-[0_4px_12px_rgba(45,90,39,0.15)] transition-transform active:scale-95";
                    
                    currentFilter = btn.getAttribute('data-filter');
                    renderTransactions();
                });
            });
        }
        
        renderTransactions();
    }
    
    if (page === 'profil_ranking_horizontal_ranking') {
        const logoutBtn = appContainer.querySelector('button:has(span:contains("logout"))');
        if(logoutBtn) {
            logoutBtn.addEventListener('click', () => {
                if (window.openLogoutModal) {
                    window.openLogoutModal();
                } else {
                    // Fallback
                    if(confirm("Apakah Anda yakin ingin keluar dari aplikasi?")) {
                        state.isAuthenticated = false;
                        saveState();
                        navigate('login_screen');
                    }
                }
            });
        }
        
        const profileUpload = appContainer.querySelector('#profile-upload');
        if(profileUpload) {
            profileUpload.addEventListener('change', (e) => {
                const file = e.target.files[0];
                if(file) {
                    const reader = new FileReader();
                    reader.onload = function(event) {
                        state.user.profileImage = event.target.result;
                        saveState();
                        showToast("Foto profil berhasil diperbarui!");
                        bindData(page);
                    };
                    reader.readAsDataURL(file);
                }
            });
        }
    }
}

// --- Data Binding ---
function bindData(page) {
    // Dynamic text replacement helper
    const replaceText = (selector, text) => {
        const el = appContainer.querySelector(selector);
        if (el) el.textContent = text;
    };

    if (page === 'home_dashboard') {
        replaceText('h1.text-green-800', `Halo, ${state.user.name}`);
        replaceText('.text-display-lg', formatRupiah(state.user.balance));
        // Prices
        const priceSpans = appContainer.querySelectorAll('span.text-primary-container');
        if(priceSpans.length >= 3) {
            priceSpans[0].textContent = formatRupiah(state.prices.plastic) + '/kg';
            priceSpans[1].textContent = formatRupiah(state.prices.paper) + '/kg';
            priceSpans[2].textContent = formatRupiah(state.prices.metal) + '/kg';
        }
        
        const homeImg = appContainer.querySelector('#user-profile-img-home');
        if(homeImg && state.user.profileImage) homeImg.src = state.user.profileImage;
    }

    if (page === 'saldo_wallet') {
        replaceText('.text-display-lg', formatRupiah(state.user.balance));
        replaceText('.text-headline-md:contains("Poin")', `${state.user.points} Poin`);
    }

    if (page === 'tukar_poin_ke_uang') {
        replaceText('.text-display-lg', `${state.user.points}`);
    }

    if (page === 'profil_ranking_horizontal_ranking') {
        replaceText('h2.text-display-lg', state.user.name);
        const stats = appContainer.querySelectorAll('.text-headline-md');
        if(stats.length >= 2) {
            stats[0].textContent = `${state.user.totalWaste} kg`;
            stats[1].textContent = formatRupiah(state.user.balance);
        }
        
        const mainImg = appContainer.querySelector('#user-profile-img-main');
        if(mainImg && state.user.profileImage) mainImg.src = state.user.profileImage;

        const leaderboardContainer = appContainer.querySelector('#leaderboard-container');
        if (leaderboardContainer) {
            let users = [
                { name: 'Andi Wijaya', waste: 98, img: 'https://randomuser.me/api/portraits/men/32.jpg' },
                { name: 'Siti Rahma', waste: 85, img: 'https://randomuser.me/api/portraits/women/44.jpg' },
                { name: state.user.name + ' (Anda)', waste: state.user.totalWaste, img: state.user.profileImage || 'https://lh3.googleusercontent.com/aida-public/AB6AXuC_2Za9wyGSpGlTbNSUV_J4pDftrTKpZkWkpxAixcgcbWFX-rLzyR8LsWLHnSLAYheN8wv1klxD1guIxNcuGHJI8GAWsyHNb8_4CnIpsSkpdg6qlHQDnYv88NlJ1evFiOHutO0Q3m3r8_e3WlMrtRBhvCd7i6D8HacARxfuW7H5ibozvOfsy_vS4CSkDx3E2X7CcPIruyn82IzhG-_-tV-fGZIOFs_GGyJj3Sou5HsKtGl9gKkn9vfFmnayUib7heNNdAXgQHQSA-JX' }
            ];
            
            users.sort((a, b) => b.waste - a.waste);
            
            const podium = [users[1], users[0], users[2]];
            
            podium[0].rank = 2; podium[0].color = '#C0C0C0'; podium[0].textColor = 'black'; podium[0].bgPill = 'bg-slate-100'; podium[0].textPill = 'text-slate-600';
            podium[1].rank = 1; podium[1].color = '#FFD700'; podium[1].textColor = 'black'; podium[1].bgPill = 'bg-yellow-100 border border-yellow-200'; podium[1].textPill = 'text-yellow-700';
            podium[2].rank = 3; podium[2].color = '#A855F7'; podium[2].textColor = 'white'; podium[2].bgPill = 'bg-purple-50'; podium[2].textPill = 'text-purple-600';
            
            let html = `
            <div class="flex-1 flex flex-col items-center">
                <div class="relative mb-3">
                    <div class="w-16 h-16 rounded-full border-4 overflow-hidden shadow-md" style="border-color: ${podium[0].color}">
                        <img alt="${podium[0].name}" class="w-full h-full object-cover" src="${podium[0].img}"/>
                    </div>
                    <div class="absolute -bottom-1 -right-1 w-6 h-6 text-[10px] font-bold rounded-full flex items-center justify-center border-2 border-white shadow-sm" style="background-color: ${podium[0].color}; color: ${podium[0].textColor}">${podium[0].rank}</div>
                </div>
                <div class="bg-white rounded-t-xl shadow-[0_-4px_12px_rgba(0,0,0,0.05)] border-t border-x border-inverse-on-surface w-full p-3 flex flex-col items-center min-h-[100px] justify-center">
                    <p class="font-bold text-sm text-on-surface text-center leading-tight mb-1">${podium[0].name}</p>
                    <div class="${podium[0].bgPill} px-2 py-0.5 rounded-full">
                        <span class="text-[10px] font-bold ${podium[0].textPill}">${podium[0].waste} kg</span>
                    </div>
                </div>
            </div>
            
            <div class="flex-[1.2] flex flex-col items-center z-10 -mb-2">
                <div class="relative mb-4 scale-110">
                    <div class="w-20 h-20 rounded-full border-4 overflow-hidden shadow-xl ring-4 ring-yellow-400/20" style="border-color: ${podium[1].color}">
                        <img alt="${podium[1].name}" class="w-full h-full object-cover" src="${podium[1].img}"/>
                    </div>
                    <div class="absolute -top-3 left-1/2 -translate-x-1/2">
                        <span class="material-symbols-outlined text-3xl" style="color: ${podium[1].color}; font-variation-settings: 'FILL' 1;">workspace_premium</span>
                    </div>
                    <div class="absolute -bottom-1 -right-1 w-8 h-8 text-sm font-black rounded-full flex items-center justify-center border-4 border-white shadow-md" style="background-color: ${podium[1].color}; color: ${podium[1].textColor}">${podium[1].rank}</div>
                </div>
                <div class="bg-white rounded-t-2xl shadow-[0_-8px_24px_rgba(255,215,0,0.15)] border-t border-x border-yellow-100 w-full p-4 flex flex-col items-center min-h-[120px] justify-center relative overflow-hidden">
                    <div class="absolute inset-0 bg-yellow-50/30"></div>
                    <p class="font-extrabold text-md text-on-surface text-center leading-tight mb-2 relative z-10">${podium[1].name}</p>
                    <div class="${podium[1].bgPill} px-3 py-1 rounded-full relative z-10">
                        <span class="text-xs font-black ${podium[1].textPill}">${podium[1].waste} kg</span>
                    </div>
                </div>
            </div>
            
            <div class="flex-1 flex flex-col items-center">
                <div class="relative mb-3">
                    <div class="w-16 h-16 rounded-full border-4 overflow-hidden shadow-md" style="border-color: ${podium[2].color}">
                        <img alt="${podium[2].name}" class="w-full h-full object-cover" src="${podium[2].img}"/>
                    </div>
                    <div class="absolute -bottom-1 -right-1 w-6 h-6 text-[10px] font-bold rounded-full flex items-center justify-center border-2 border-white shadow-sm" style="background-color: ${podium[2].color}; color: ${podium[2].textColor}">${podium[2].rank}</div>
                </div>
                <div class="bg-white rounded-t-xl shadow-[0_-4px_12px_rgba(0,0,0,0.05)] border-t border-x border-inverse-on-surface w-full p-3 flex flex-col items-center min-h-[100px] justify-center">
                    <p class="font-bold text-sm text-on-surface text-center leading-tight mb-1">${podium[2].name}</p>
                    <div class="${podium[2].bgPill} px-2 py-0.5 rounded-full">
                        <span class="text-[10px] font-bold ${podium[2].textPill}">${podium[2].waste} kg</span>
                    </div>
                </div>
            </div>`;
            
            leaderboardContainer.innerHTML = html;
        }
    }
}

// --- Navigation Utils ---
// Custom pseudo-selector for text matching
jQueryLikeContains();

function jQueryLikeContains() {
    // Simple polyfill-like extension for querySelector to support :contains
    const originalQuerySelector = Element.prototype.querySelector;
    const originalQuerySelectorAll = Element.prototype.querySelectorAll;

    Element.prototype.querySelector = function(selectors) {
        if (selectors.includes(':contains(')) {
            const match = selectors.match(/(.*?):contains\("(.*?)"\)(.*)/) || selectors.match(/(.*?):contains\('(.*?)'\)(.*)/) || selectors.match(/(.*?):contains\((.*?)\)(.*)/);
            if (match) {
                const tag = match[1] || '*';
                const text = match[2];
                const els = originalQuerySelectorAll.call(this, tag);
                for (let i = 0; i < els.length; i++) {
                    if (els[i].textContent.includes(text)) return els[i];
                }
                return null;
            }
        }
        return originalQuerySelector.call(this, selectors);
    };
    
    Element.prototype.querySelectorAll = function(selectors) {
        if (selectors.includes(':contains(')) {
            const match = selectors.match(/(.*?):contains\("(.*?)"\)(.*)/) || selectors.match(/(.*?):contains\('(.*?)'\)(.*)/) || selectors.match(/(.*?):contains\((.*?)\)(.*)/);
            if (match) {
                const tag = match[1] || '*';
                const text = match[2];
                const els = originalQuerySelectorAll.call(this, tag);
                const result = [];
                for (let i = 0; i < els.length; i++) {
                    if (els[i].textContent.includes(text)) result.push(els[i]);
                }
                return result;
            }
        }
        return originalQuerySelectorAll.call(this, selectors);
    };
}


function setupBottomNavigation(page) {
    const globalNav = document.getElementById('global-bottom-nav');
    if (!globalNav) return;

    // Hide navigation on specific pages
    if (page === 'login_screen' || page === 'chat_petugas' || page === 'tukar_poin_ke_uang') {
        globalNav.classList.add('translate-y-full');
        setTimeout(() => globalNav.style.display = 'none', 300);
    } else {
        globalNav.style.display = 'flex';
        setTimeout(() => globalNav.classList.remove('translate-y-full'), 10);
    }

    const navs = globalNav.querySelectorAll('.nav-item');
    navs.forEach(nav => {
        const targetPage = nav.getAttribute('data-page');
        const isActive = page === targetPage;

        const iconContainer = nav.querySelector('.nav-icon-container');
        const icon = nav.querySelector('.material-symbols-outlined');
        const textLabel = nav.querySelector('span:not(.material-symbols-outlined)');

        if (isActive) {
            nav.classList.add('text-green-800');
            nav.classList.remove('text-zinc-400');
            textLabel.classList.add('text-green-800');
            if (iconContainer) iconContainer.classList.add('bg-surface-container-low');
            if (icon) icon.style.fontVariationSettings = '"FILL" 1';
        } else {
            nav.classList.remove('text-green-800');
            nav.classList.add('text-zinc-400');
            textLabel.classList.remove('text-green-800');
            if (iconContainer) iconContainer.classList.remove('bg-surface-container-low');
            if (icon) icon.style.fontVariationSettings = '"FILL" 0';
        }
    });
}

// Global Nav Event Listener (Run Once)
const globalNav = document.getElementById('global-bottom-nav');
if (globalNav) {
    globalNav.querySelectorAll('.nav-item').forEach(nav => {
        nav.addEventListener('click', (e) => {
            e.preventDefault();
            const targetPage = nav.getAttribute('data-page');
            if (targetPage) navigate(targetPage);
        });
    });
}

// Initial load
navigate(state.isAuthenticated ? 'home_dashboard' : 'login_screen');

// --- Global Modals ---
window.openEducationModal = (element) => {
    const title = element.querySelector('h4').textContent;
    const desc = element.querySelector('p').textContent;
    const imgSrc = element.querySelector('img').src;
    
    const modal = document.querySelector('#education-modal');
    const backdrop = document.querySelector('#education-backdrop');
    const content = document.querySelector('#education-content');
    
    if (modal && backdrop && content) {
        document.querySelector('#edu-modal-title').textContent = title;
        document.querySelector('#edu-modal-img').src = imgSrc;
        
        // Build detailed dummy content based on title
        let detailHtml = `<p class="font-bold text-on-surface">${desc}</p>`;
        if (title.includes('Plastik')) {
            detailHtml += `<p class="mt-2">Sampah plastik menjadi salah satu polutan terbesar di dunia karena membutuhkan ratusan tahun untuk terurai. Dampak negatifnya sangat terasa pada pencemaran tanah dan ekosistem laut. Kurangi penggunaan plastik sekali pakai, gunakan tas belanja berbahan kain, dan pastikan membuang limbah plastik pada tempat sampah daur ulang agar dapat diproses menjadi bijih plastik kembali secara efisien.</p>`;
        } else {
            detailHtml += `<p class="mt-2">Memilah sampah dari sumbernya sangat krusial untuk mencegah tercampurnya limbah organik yang membusuk dengan bahan anorganik yang bernilai jual (seperti kertas dan logam). Pastikan untuk selalu memisahkan sampah kering dan sampah basah, serta mencuci bersih kemasan plastik atau kaleng sebelum disetorkan ke bank sampah.</p>`;
        }
        
        document.querySelector('#edu-modal-body').innerHTML = detailHtml;
        
        modal.classList.remove('hidden');
        void modal.offsetWidth; // trigger reflow
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('translate-y-full');
    }
};

window.closeEducationModal = () => {
    const modal = document.querySelector('#education-modal');
    const backdrop = document.querySelector('#education-backdrop');
    const content = document.querySelector('#education-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.add('translate-y-full');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};

window.openTop10Modal = () => {
    const modal = document.querySelector('#top10-modal');
    const backdrop = document.querySelector('#top10-backdrop');
    const content = document.querySelector('#top10-content');
    const listContainer = document.querySelector('#top10-list-container');
    
    if (modal && backdrop && content && listContainer) {
        // Generate dynamic top 10 list
        let users = [
            { name: 'Andi Wijaya', waste: 98, img: 'https://randomuser.me/api/portraits/men/32.jpg' },
            { name: 'Siti Rahma', waste: 85, img: 'https://randomuser.me/api/portraits/women/44.jpg' },
            { name: 'Budi Santoso', waste: 75, img: 'https://randomuser.me/api/portraits/men/45.jpg' },
            { name: 'Rina Kusuma', waste: 62, img: 'https://randomuser.me/api/portraits/women/68.jpg' },
            { name: 'Dedi Pratama', waste: 50, img: 'https://randomuser.me/api/portraits/men/22.jpg' },
            { name: 'Ayu Lestari', waste: 42, img: 'https://randomuser.me/api/portraits/women/33.jpg' },
            { name: 'Hendra Saputra', waste: 35, img: 'https://randomuser.me/api/portraits/men/62.jpg' },
            { name: 'Nina Wati', waste: 28, img: 'https://randomuser.me/api/portraits/women/12.jpg' },
            { name: 'Eko Purwanto', waste: 15, img: 'https://randomuser.me/api/portraits/men/78.jpg' },
            { name: state.user.name + ' (Anda)', waste: state.user.totalWaste, img: state.user.profileImage || 'https://lh3.googleusercontent.com/aida-public/AB6AXuC_2Za9wyGSpGlTbNSUV_J4pDftrTKpZkWkpxAixcgcbWFX-rLzyR8LsWLHnSLAYheN8wv1klxD1guIxNcuGHJI8GAWsyHNb8_4CnIpsSkpdg6qlHQDnYv88NlJ1evFiOHutO0Q3m3r8_e3WlMrtRBhvCd7i6D8HacARxfuW7H5ibozvOfsy_vS4CSkDx3E2X7CcPIruyn82IzhG-_-tV-fGZIOFs_GGyJj3Sou5HsKtGl9gKkn9vfFmnayUib7heNNdAXgQHQSA-JX', isCurrent: true }
        ];
        
        users.sort((a, b) => b.waste - a.waste);
        
        let html = '';
        users.slice(0, 10).forEach((u, index) => {
            const rank = index + 1;
            let rankHtml = '';
            let bgClass = u.isCurrent ? 'bg-primary-container/20 border-primary-container/30' : 'bg-surface-container-lowest border-surface-variant';
            
            if (rank === 1) {
                rankHtml = `<div class="w-8 h-8 rounded-full bg-yellow-100 flex items-center justify-center text-yellow-600 font-bold border border-yellow-200">1</div>`;
            } else if (rank === 2) {
                rankHtml = `<div class="w-8 h-8 rounded-full bg-slate-100 flex items-center justify-center text-slate-500 font-bold border border-slate-200">2</div>`;
            } else if (rank === 3) {
                rankHtml = `<div class="w-8 h-8 rounded-full bg-orange-100 flex items-center justify-center text-orange-600 font-bold border border-orange-200">3</div>`;
            } else {
                rankHtml = `<div class="w-8 h-8 rounded-full flex items-center justify-center text-on-surface-variant font-bold">${rank}</div>`;
            }
            
            html += `
            <div class="flex items-center gap-md p-md rounded-2xl border ${bgClass} shadow-sm">
                ${rankHtml}
                <div class="w-12 h-12 rounded-full overflow-hidden border-2 border-white shadow-sm shrink-0">
                    <img src="${u.img}" alt="${u.name}" class="w-full h-full object-cover">
                </div>
                <div class="flex-1 min-w-0">
                    <p class="font-title-sm text-title-sm text-on-surface truncate ${u.isCurrent ? 'font-extrabold text-primary' : ''}">${u.name}</p>
                    <p class="font-body-sm text-[12px] text-on-surface-variant">Total Terkumpul</p>
                </div>
                <div class="bg-surface-container-high px-3 py-1 rounded-full">
                    <span class="font-bold text-sm ${u.isCurrent ? 'text-primary' : 'text-on-surface'}">${u.waste} kg</span>
                </div>
            </div>
            `;
        });
        
        listContainer.innerHTML = html;
        
        modal.classList.remove('hidden');
        void modal.offsetWidth;
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('translate-y-full');
    }
};

window.closeTop10Modal = () => {
    const modal = document.querySelector('#top10-modal');
    const backdrop = document.querySelector('#top10-backdrop');
    const content = document.querySelector('#top10-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.add('translate-y-full');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};


window.openLogoutModal = () => {
    const modal = document.querySelector('#logout-modal');
    const backdrop = document.querySelector('#logout-backdrop');
    const content = document.querySelector('#logout-content');
    
    if (modal && backdrop && content) {
        modal.classList.remove('hidden');
        void modal.offsetWidth; // trigger reflow
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('scale-95', 'opacity-0');
        content.classList.add('scale-100', 'opacity-100');
    }
};

window.closeLogoutModal = () => {
    const modal = document.querySelector('#logout-modal');
    const backdrop = document.querySelector('#logout-backdrop');
    const content = document.querySelector('#logout-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.remove('scale-100', 'opacity-100');
        content.classList.add('scale-95', 'opacity-0');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};

window.confirmLogout = () => {
    window.closeLogoutModal();
    setTimeout(() => {
        state.isAuthenticated = false;
        saveState();
        navigate('login_screen');
    }, 300); // Wait for modal animation to finish
};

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

    /* if (modal && backdrop && content) {
        document.querySelector('#edu-modal-title').textContent = title;
        document.querySelector('#edu-modal-img').src = imgSrc;
        
        // Build detailed dummy content based on title
        let detailHtml = `<p class="font-bold text-on-surface">${desc}</p>`;
        if (title.includes('Plastik')) {
            detailHtml += `<p class="mt-2">Sampah plastik menjadi salah satu polutan terbesar di dunia karena membutuhkan ratusan tahun untuk terurai. Dampak negatifnya sangat terasa pada pencemaran tanah dan ekosistem laut. Kurangi penggunaan plastik sekali pakai, gunakan tas belanja berbahan kain, dan pastikan membuang limbah plastik pada tempat sampah daur ulang agar dapat diproses menjadi bijih plastik kembali secara efisien.</p>`;
        } else {
            detailHtml += `<p class="mt-2">Memilah sampah dari sumbernya sangat krusial untuk mencegah tercampurnya limbah organik yang membusuk dengan bahan anorganik yang bernilai jual (seperti kertas dan logam). Pastikan untuk selalu memisahkan sampah kering dan sampah basah, serta mencuci bersih kemasan plastik atau kaleng sebelum disetorkan ke bank sampah.</p>`;
        }
        
        document.querySelector('#edu-modal-body').innerHTML = detailHtml;
        
        modal.classList.remove('hidden');
        void modal.offsetWidth; // trigger reflow
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('translate-y-full');
    }
};

window.closeEducationModal = () => {
    const modal = document.querySelector('#education-modal');
    const backdrop = document.querySelector('#education-backdrop');
    const content = document.querySelector('#education-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.add('translate-y-full');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};

window.openTop10Modal = () => {
    const modal = document.querySelector('#top10-modal');
    const backdrop = document.querySelector('#top10-backdrop');
    const content = document.querySelector('#top10-content');
    const listContainer = document.querySelector('#top10-list-container');
    
    if (modal && backdrop && content && listContainer) {
        // Generate dynamic top 10 list
        let users = [
            { name: 'Andi Wijaya', waste: 98, img: 'https://randomuser.me/api/portraits/men/32.jpg' },
            { name: 'Siti Rahma', waste: 85, img: 'https://randomuser.me/api/portraits/women/44.jpg' },
            { name: 'Budi Santoso', waste: 75, img: 'https://randomuser.me/api/portraits/men/45.jpg' },
            { name: 'Rina Kusuma', waste: 62, img: 'https://randomuser.me/api/portraits/women/68.jpg' },
            { name: 'Dedi Pratama', waste: 50, img: 'https://randomuser.me/api/portraits/men/22.jpg' },
            { name: 'Ayu Lestari', waste: 42, img: 'https://randomuser.me/api/portraits/women/33.jpg' },
            { name: 'Hendra Saputra', waste: 35, img: 'https://randomuser.me/api/portraits/men/62.jpg' },
            { name: 'Nina Wati', waste: 28, img: 'https://randomuser.me/api/portraits/women/12.jpg' },
            { name: 'Eko Purwanto', waste: 15, img: 'https://randomuser.me/api/portraits/men/78.jpg' },
            { name: state.user.name + ' (Anda)', waste: state.user.totalWaste, img: state.user.profileImage || 'https://lh3.googleusercontent.com/aida-public/AB6AXuC_2Za9wyGSpGlTbNSUV_J4pDftrTKpZkWkpxAixcgcbWFX-rLzyR8LsWLHnSLAYheN8wv1klxD1guIxNcuGHJI8GAWsyHNb8_4CnIpsSkpdg6qlHQDnYv88NlJ1evFiOHutO0Q3m3r8_e3WlMrtRBhvCd7i6D8HacARxfuW7H5ibozvOfsy_vS4CSkDx3E2X7CcPIruyn82IzhG-_-tV-fGZIOFs_GGyJj3Sou5HsKtGl9gKkn9vfFmnayUib7heNNdAXgQHQSA-JX', isCurrent: true }
        ];
        
        users.sort((a, b) => b.waste - a.waste);
        
        let html = '';
        users.slice(0, 10).forEach((u, index) => {
            const rank = index + 1;
            let rankHtml = '';
            let bgClass = u.isCurrent ? 'bg-primary-container/20 border-primary-container/30' : 'bg-surface-container-lowest border-surface-variant';
            
            if (rank === 1) {
                rankHtml = `<div class="w-8 h-8 rounded-full bg-yellow-100 flex items-center justify-center text-yellow-600 font-bold border border-yellow-200">1</div>`;
            } else if (rank === 2) {
                rankHtml = `<div class="w-8 h-8 rounded-full bg-slate-100 flex items-center justify-center text-slate-500 font-bold border border-slate-200">2</div>`;
            } else if (rank === 3) {
                rankHtml = `<div class="w-8 h-8 rounded-full bg-orange-100 flex items-center justify-center text-orange-600 font-bold border border-orange-200">3</div>`;
            } else {
                rankHtml = `<div class="w-8 h-8 rounded-full flex items-center justify-center text-on-surface-variant font-bold">${rank}</div>`;
            }
            
            html += `
            <div class="flex items-center gap-md p-md rounded-2xl border ${bgClass} shadow-sm">
                ${rankHtml}
                <div class="w-12 h-12 rounded-full overflow-hidden border-2 border-white shadow-sm shrink-0">
                    <img src="${u.img}" alt="${u.name}" class="w-full h-full object-cover">
                </div>
                <div class="flex-1 min-w-0">
                    <p class="font-title-sm text-title-sm text-on-surface truncate ${u.isCurrent ? 'font-extrabold text-primary' : ''}">${u.name}</p>
                    <p class="font-body-sm text-[12px] text-on-surface-variant">Total Terkumpul</p>
                </div>
                <div class="bg-surface-container-high px-3 py-1 rounded-full">
                    <span class="font-bold text-sm ${u.isCurrent ? 'text-primary' : 'text-on-surface'}">${u.waste} kg</span>
                </div>
            </div>
            `;
        });
        
        listContainer.innerHTML = html;
        
        modal.classList.remove('hidden');
        void modal.offsetWidth;
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('translate-y-full');
    }
};

window.closeTop10Modal = () => {
    const modal = document.querySelector('#top10-modal');
    const backdrop = document.querySelector('#top10-backdrop');
    const content = document.querySelector('#top10-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.add('translate-y-full');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};


window.openLogoutModal = () => {
    const modal = document.querySelector('#logout-modal');
    const backdrop = document.querySelector('#logout-backdrop');
    const content = document.querySelector('#logout-content');
    
    if (modal && backdrop && content) {
        modal.classList.remove('hidden');
        void modal.offsetWidth; // trigger reflow
        backdrop.classList.remove('opacity-0');
        backdrop.classList.add('opacity-100');
        content.classList.remove('scale-95', 'opacity-0');
        content.classList.add('scale-100', 'opacity-100');
    }
};

window.closeLogoutModal = () => {
    const modal = document.querySelector('#logout-modal');
    const backdrop = document.querySelector('#logout-backdrop');
    const content = document.querySelector('#logout-content');
    
    if (modal && backdrop && content) {
        backdrop.classList.remove('opacity-100');
        backdrop.classList.add('opacity-0');
        content.classList.remove('scale-100', 'opacity-100');
        content.classList.add('scale-95', 'opacity-0');
        setTimeout(() => modal.classList.add('hidden'), 300);
    }
};

window.confirmLogout = () => {
    window.closeLogoutModal();
    setTimeout(() => {
        state.isAuthenticated = false;
        saveState();
        navigate('login_screen');
    }, 300); // Wait for modal animation to finish
};
--- CORRUPTED CHUNK END --- */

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
        setTimeout(() => {
            modal.classList.add('hidden');
            if(window.switchSettingsView) window.switchSettingsView('main');
        }, 300);
    }
};

window.switchSettingsView = (viewName) => {
    const views = ['main', 'account', 'security', 'help', 'about'];
    views.forEach(v => {
        const el = document.getElementById('settings-view-' + v);
        if (el) {
            if (v === viewName) {
                el.classList.remove('hidden');
                el.classList.add('flex');
            } else {
                el.classList.add('hidden');
                el.classList.remove('flex');
            }
        }
    });
};

window.showToast = (message) => {
    const container = document.getElementById('toast-container');
    if (!container) return;
    
    const toast = document.createElement('div');
    toast.className = 'bg-inverse-surface text-inverse-on-surface font-body-sm px-4 py-3 rounded-lg shadow-lg transform transition-all duration-300 translate-y-[-100%] opacity-0 flex items-center gap-3';
    toast.innerHTML = `
        <span class="material-symbols-outlined text-[18px] text-primary-fixed">check_circle</span>
        ${message}
    `;
    
    container.appendChild(toast);
    
    // Animate in
    requestAnimationFrame(() => {
        toast.classList.remove('translate-y-[-100%]', 'opacity-0');
        toast.classList.add('translate-y-0', 'opacity-100');
    });
    
    // Remove after 3 seconds
    setTimeout(() => {
        toast.classList.remove('translate-y-0', 'opacity-100');
        toast.classList.add('translate-y-[-100%]', 'opacity-0');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
};
