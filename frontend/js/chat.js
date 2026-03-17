// Main chat controller

// Constants for localStorage keys
const STORAGE_KEYS = {
    CODE: 'errorbot_saved_code',
    QUESTION: 'errorbot_saved_question'
};

// Load saved data on startup
window.addEventListener('DOMContentLoaded', () => {
    const savedCode = localStorage.getItem(STORAGE_KEYS.CODE);
    const savedQuestion = localStorage.getItem(STORAGE_KEYS.QUESTION);
    
    if (savedCode) document.getElementById('code-input').value = savedCode;
    if (savedQuestion) document.getElementById('user-question').value = savedQuestion;
});

// Save to localStorage on input
document.getElementById('code-input').addEventListener('input', (e) => {
    localStorage.setItem(STORAGE_KEYS.CODE, e.target.value);
});

document.getElementById('user-question').addEventListener('input', (e) => {
    localStorage.setItem(STORAGE_KEYS.QUESTION, e.target.value);
});

// Clear All functionality
document.getElementById('clear-btn').addEventListener('click', () => {
    if (confirm('Clear both code and question?')) {
        document.getElementById('code-input').value = '';
        document.getElementById('user-question').value = '';
        localStorage.removeItem(STORAGE_KEYS.CODE);
        localStorage.removeItem(STORAGE_KEYS.QUESTION);
        
        // Hide response area on clear
        const responseArea = document.getElementById('response-area');
        const welcomeMsg = document.getElementById('welcome-msg');
        if (responseArea) responseArea.classList.add('hidden');
        if (welcomeMsg) welcomeMsg.classList.remove('hidden');
    }
});

document.getElementById('analyze-btn').addEventListener('click', async () => {
    const code = document.getElementById('code-input').value;
    const question = document.getElementById('user-question').value;
    
    if (!code.trim()) {
        alert('Please paste some code first!');
        return;
    }
    
    setBtnLoading(true);
    
    try {
        const result = await analyzeCode(code, question);
        showAnalysis(result.explanation);
    } catch (error) {
        alert('Something went wrong. Is the backend running?');
    } finally {
        setBtnLoading(false);
    }
});
