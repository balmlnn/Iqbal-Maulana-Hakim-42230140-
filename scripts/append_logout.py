with open('app.js', 'r', encoding='utf-8') as f:
    content = f.read()

append_code = """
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
"""

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(content + "\n" + append_code)

print("Appended logout modal logic to app.js")
