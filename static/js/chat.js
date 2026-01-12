let currentAccountNumber = null;

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    const accountInput = document.getElementById('accountInput');
    const setAccountBtn = document.getElementById('setAccountBtn');
    const messageInput = document.getElementById('messageInput');
    const sendBtn = document.getElementById('sendBtn');

    // Set account on button click
    setAccountBtn.addEventListener('click', setAccount);
    
    // Set account on Enter key in account input
    accountInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            setAccount();
        }
    });

    // Send message on button click
    sendBtn.addEventListener('click', sendMessage);
    
    // Send message on Enter key
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
});

async function setAccount() {
    const accountInput = document.getElementById('accountInput');
    const setAccountBtn = document.getElementById('setAccountBtn');
    const accountNumber = accountInput.value.trim().toUpperCase();
    
    if (!accountNumber) {
        alert('Please enter an account number');
        return;
    }

    // Disable button and show spinner
    setAccountBtn.disabled = true;
    const originalBtnText = setAccountBtn.innerHTML;
    setAccountBtn.innerHTML = '<div class="loading" style="display: inline-block; width: 16px; height: 16px; margin-right: 8px;"></div> Loading...';

    try {
        const response = await fetch('/api/set-account', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ account_number: accountNumber })
        });

        const data = await response.json();

        // Re-enable button
        setAccountBtn.disabled = false;
        setAccountBtn.innerHTML = originalBtnText;

        if (response.ok) {
            currentAccountNumber = accountNumber;
            
            // Hide account section, show chat
            document.getElementById('accountSection').style.display = 'none';
            document.getElementById('chatContainer').style.display = 'flex';
            
            // Clear chat messages
            const chatMessages = document.getElementById('chatMessages');
            chatMessages.innerHTML = '';
            
            // Add welcome message
            addMessage('assistant', data.welcome_message);
            
            // Add orders list
            if (data.orders_list) {
                addMessage('assistant', data.orders_list);
            }
        } else {
            alert(`Error: ${data.error}`);
        }
    } catch (error) {
        console.error('Error:', error);
        // Re-enable button
        setAccountBtn.disabled = false;
        setAccountBtn.innerHTML = originalBtnText;
        alert('Failed to set account. Please try again.');
    }
}

async function sendMessage() {
    const messageInput = document.getElementById('messageInput');
    const message = messageInput.value.trim();
    
    if (!message) return;
    
    if (!currentAccountNumber) {
        alert('Please set your account number first');
        return;
    }

    // Add user message to chat
    addMessage('user', message);
    messageInput.value = '';

    // Show loading indicator
    const loadingId = addMessage('assistant', '<div class="loading"></div>');

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                account_number: currentAccountNumber
            })
        });

        const data = await response.json();

        // Remove loading indicator
        removeMessage(loadingId);

        if (response.ok) {
            addMessage('assistant', data.response);
        } else {
            addMessage('assistant', `Error: ${data.error}`, true);
        }
    } catch (error) {
        console.error('Error:', error);
        removeMessage(loadingId);
        addMessage('assistant', 'Failed to send message. Please try again.', true);
    }
}

function addMessage(role, content, isError = false) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    const messageId = 'msg-' + Date.now();
    messageDiv.id = messageId;
    messageDiv.className = `message ${role}`;
    
    if (isError) {
        messageDiv.innerHTML = `<div class="error-message">${escapeHtml(content)}</div>`;
    } else {
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = formatMessage(content);
        messageDiv.appendChild(contentDiv);
        
        const timeDiv = document.createElement('div');
        timeDiv.className = 'message-time';
        timeDiv.textContent = new Date().toLocaleTimeString();
        messageDiv.appendChild(timeDiv);
    }
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    return messageId;
}

function removeMessage(messageId) {
    const message = document.getElementById(messageId);
    if (message) {
        message.remove();
    }
}

function formatMessage(content) {
    // Special handling for loading indicator so HTML renders as spinner
    if (content.trim() === '<div class="loading"></div>') {
        return content;
    }
    
    // Format markdown-like syntax
    content = escapeHtml(content);
    
    // Bold text
    content = content.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Order IDs as clickable
    content = content.replace(/(ORD-\d+)/g, '<span class="order-id" onclick="queryOrder(\'$1\')" style="color: #667eea; cursor: pointer; text-decoration: underline;">$1</span>');
    
    // Line breaks
    content = content.replace(/\n/g, '<br>');
    
    return content;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

async function queryOrder(orderId) {
    // Show loading indicator
    const loadingId = addMessage('assistant', '<div class="loading"></div>');
    
    try {
        // Use chat API which will extract order ID and return only that order's details
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: `Show details for ${orderId}`,
                account_number: currentAccountNumber
            })
        });
        
        const data = await response.json();
        
        // Remove loading indicator
        removeMessage(loadingId);
        
        if (response.ok) {
            // Display only this order's details
            addMessage('assistant', data.response);
        } else {
            addMessage('assistant', `Error: ${data.error}`, true);
        }
    } catch (error) {
        console.error('Error:', error);
        removeMessage(loadingId);
        addMessage('assistant', 'Failed to fetch order details. Please try again.', true);
    }
}

async function showOrders() {
    if (!currentAccountNumber) {
        alert('Please set your account number first');
        return;
    }

    try {
        const response = await fetch('/api/get-orders');
        const data = await response.json();

        if (response.ok) {
            let ordersText = 'Here are your recent orders:\n\n';
            data.orders.forEach((order, idx) => {
                ordersText += `${idx + 1}. ${order.order_id} - ${order.status}\n`;
                ordersText += `   Items: ${order.items.join(', ')}\n`;
                ordersText += `   Date: ${order.order_date}\n\n`;
            });
            addMessage('assistant', ordersText);
        }
    } catch (error) {
        console.error('Error:', error);
    }
}

async function resetChat() {
    if (confirm('Are you sure you want to reset the chat?')) {
        try {
            await fetch('/api/reset', { method: 'POST' });
            currentAccountNumber = null;
            document.getElementById('accountSection').style.display = 'block';
            document.getElementById('chatContainer').style.display = 'none';
            document.getElementById('accountInput').value = '';
            document.getElementById('chatMessages').innerHTML = '';
        } catch (error) {
            console.error('Error:', error);
        }
    }
}

