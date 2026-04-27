// DOM Elements
const chatContainer = document.getElementById('chatContainer');
const queryInput = document.getElementById('queryInput');
const sendButton = document.getElementById('sendButton');
const loadingSpinner = document.getElementById('loadingSpinner');

// Enable chat on load (document is pre-loaded)
window.addEventListener('load', () => {
    checkHealth();
    queryInput.focus();
});

// Send Query
async function sendQuery() {
    const query = queryInput.value.trim();
    
    if (!query) return;
    
    // Clear welcome message on first query
    const welcomeMsg = chatContainer.querySelector('.welcome-message');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }
    
    // Add user message to chat
    addMessage(query, 'user');
    
    // Clear input
    queryInput.value = '';
    queryInput.style.height = 'auto';
    
    // Disable input while processing
    queryInput.disabled = true;
    sendButton.disabled = true;
    
    showLoading(true);
    
    try {
        const response = await fetch('/query', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            addMessage(data.answer, 'assistant', data.sources);
        } else {
            addMessage(`Error: ${data.detail}`, 'assistant');
        }
    } catch (error) {
        addMessage(`Error: ${error.message}`, 'assistant');
    } finally {
        showLoading(false);
        queryInput.disabled = false;
        sendButton.disabled = false;
        queryInput.focus();
    }
}

// Add Message to Chat
function addMessage(content, role, sources = []) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message message-${role}`;
    
    const label = document.createElement('div');
    label.className = 'message-label';
    label.textContent = role === 'user' ? 'You' : 'AI Assistant';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;
    
    // Add sources if available
    if (sources && sources.length > 0) {
        const sourcesDiv = document.createElement('div');
        sourcesDiv.className = 'sources';
        sourcesDiv.innerHTML = '<strong>Sources:</strong>';
        
        sources.forEach(source => {
            const sourceLine = document.createElement('div');
            sourceLine.textContent = `Page ${source.page || 'unknown'}`;
            sourcesDiv.appendChild(sourceLine);
        });
        
        contentDiv.appendChild(sourcesDiv);
    }
    
    messageDiv.appendChild(label);
    messageDiv.appendChild(contentDiv);
    chatContainer.appendChild(messageDiv);
    
    // Scroll to bottom
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

// Show/Hide Loading Spinner
function showLoading(show) {
    loadingSpinner.style.display = show ? 'flex' : 'none';
}

// Send Button Click Handler
sendButton.addEventListener('click', sendQuery);

// Enter Key Handler (Shift+Enter for new line, Enter to send)
queryInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendQuery();
    }
});

// Auto-resize textarea
queryInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 150) + 'px';
});

// Check health on load
async function checkHealth() {
    try {
        const response = await fetch('/health');
        const data = await response.json();
        console.log('Health check:', data);
    } catch (error) {
        console.error('Health check failed:', error);
    }
}

// Initialize
checkHealth();
