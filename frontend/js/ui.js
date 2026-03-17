// UI helper functions for DOM manipulation
function showAnalysis(content) {
    const welcomeMsg = document.getElementById('welcome-msg');
    const responseArea = document.getElementById('response-area');
    const chatOutput = document.getElementById('chat-output');
    const chatContainer = document.getElementById('chat-container');
    
    if (welcomeMsg) welcomeMsg.classList.add('hidden');
    
    responseArea.classList.remove('hidden');
    chatOutput.innerHTML = formatResponse(content);
    
    // Smooth scroll to the response
    chatContainer.scrollTo({
        top: chatContainer.scrollHeight,
        behavior: 'smooth'
    });
}

function formatResponse(content) {
    // Preserve line breaks and detect basic patterns like - Point: or Problem:
    return `<div class="text-white/90 text-sm leading-relaxed whitespace-pre-line">
        ${content.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')}
    </div>`;
}

function setBtnLoading(isLoading) {
    const btn = document.getElementById('analyze-btn');
    const btnText = btn.querySelector('span');
    
    if (isLoading) {
        btn.disabled = true;
        btnText.innerText = 'Analyzing...';
        btn.classList.add('opacity-50', 'cursor-not-allowed');
    } else {
        btn.disabled = false;
        btnText.innerText = 'Analyze';
        btn.classList.remove('opacity-50', 'cursor-not-allowed');
    }
}
