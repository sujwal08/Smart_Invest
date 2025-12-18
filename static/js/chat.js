// SmartInvest Chat JavaScript

// DOM Elements
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatMessages = document.getElementById('chatMessages');
const typingIndicator = document.getElementById('typingIndicator');
const suggestionChips = document.querySelectorAll('.suggestion-chip');

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    // Focus on input
    messageInput.focus();
    
    // Setup suggestion chip listeners
    suggestionChips.forEach(chip => {
        chip.addEventListener('click', function() {
            const query = this.getAttribute('data-query');
            messageInput.value = query;
            messageInput.focus();
        });
    });
    
    // Setup form submission
    chatForm.addEventListener('submit', handleSubmit);
});

/**
 * Handle form submission
 */
async function handleSubmit(e) {
    e.preventDefault();
    
    const message = messageInput.value.trim();
    
    if (!message) return;
    
    // Add user message to chat
    addUserMessage(message);
    
    // Clear input
    messageInput.value = '';
    
    // Disable input while processing
    setInputState(false);
    
    // Show typing indicator
    showTypingIndicator();
    
    try {
        // Send message to API
        const response = await sendMessageToAPI(message);
        
        // Hide typing indicator
        hideTypingIndicator();
        
        // Add bot response to chat
        addBotMessage(response.response);
        
    } catch (error) {
        console.error('Error:', error);
        hideTypingIndicator();
        addBotMessage('❌ Sorry, something went wrong. Please try again.');
    } finally {
        // Re-enable input
        setInputState(true);
        messageInput.focus();
    }
}

/**
 * Send message to API endpoint
 */
async function sendMessageToAPI(message) {
    const response = await fetch('/api/chat/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: message })
    });
    
    if (!response.ok) {
        throw new Error('API request failed');
    }
    
    return await response.json();
}

/**
 * Add user message to chat
 */
function addUserMessage(text) {
    const messageDiv = createMessageElement(text, 'user-message');
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

/**
 * Add bot message to chat
 */
function addBotMessage(text) {
    const messageDiv = createMessageElement(text, 'bot-message');
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

/**
 * Create message element
 */
function createMessageElement(text, className) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';
    
    // Format text with basic markdown support
    textDiv.innerHTML = formatMessage(text);
    
    const timeDiv = document.createElement('div');
    timeDiv.className = 'message-time';
    timeDiv.textContent = getCurrentTime();
    
    contentDiv.appendChild(textDiv);
    contentDiv.appendChild(timeDiv);
    messageDiv.appendChild(contentDiv);
    
    return messageDiv;
}

/**
 * Format message text (basic markdown-like formatting)
 */
function formatMessage(text) {
    // Replace **bold** with <strong>
    text = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Replace line breaks with <br>
    text = text.replace(/\n/g, '<br>');
    
    // Replace • bullets
    text = text.replace(/^• /gm, '&bull; ');
    
    return text;
}

/**
 * Get current time formatted as HH:MM AM/PM
 */
function getCurrentTime() {
    const now = new Date();
    let hours = now.getHours();
    const minutes = now.getMinutes();
    const ampm = hours >= 12 ? 'PM' : 'AM';
    
    hours = hours % 12;
    hours = hours ? hours : 12; // 0 should be 12
    
    const minutesStr = minutes < 10 ? '0' + minutes : minutes;
    
    return `${hours}:${minutesStr} ${ampm}`;
}

/**
 * Show typing indicator
 */
function showTypingIndicator() {
    typingIndicator.style.display = 'flex';
    scrollToBottom();
}

/**
 * Hide typing indicator
 */
function hideTypingIndicator() {
    typingIndicator.style.display = 'none';
}

/**
 * Enable/disable input and button
 */
function setInputState(enabled) {
    messageInput.disabled = !enabled;
    sendButton.disabled = !enabled;
}

/**
 * Scroll chat to bottom smoothly
 */
function scrollToBottom() {
    // Small delay to ensure DOM is updated
    setTimeout(() => {
        chatMessages.parentElement.scrollTo({
            top: chatMessages.parentElement.scrollHeight,
            behavior: 'smooth'
        });
    }, 100);
}

/**
 * Handle Enter key (submit) and Shift+Enter (new line)
 */
messageInput.addEventListener('keydown', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event('submit'));
    }
});
