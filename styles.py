CSS = """
/* Main container styling */
#chat-container {
    position: fixed !important;
    bottom: 20px !important;
    right: 20px !important;
    width: 350px !important;
    z-index: 9999 !important;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1) !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

/* Header styling */
#chat-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    padding: 12px 16px !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
    border-radius: 12px 12px 0 0 !important;
}

#chat-header h3 {
    margin: 0 !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* Toggle button styling */
#toggle-btn {
    background: rgba(255, 255, 255, 0.2) !important;
    color: white !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
    border-radius: 6px !important;
    padding: 6px 12px !important;
    font-size: 12px !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
}

#toggle-btn:hover {
    background: rgba(255, 255, 255, 0.3) !important;
    transform: translateY(-1px) !important;
}

/* Chat body container */
#chat-body {
    background-color: #ffffff !important;
    border-radius: 0 0 12px 12px !important;
    overflow: hidden !important;
}

/* Chatbot messages area */
#chat-body .gr-chatbot {
    height: 300px !important;
    max-height: 300px !important;
    background-color: #f8fafc !important;
    border: none !important;
    border-radius: 0 !important;
    padding: 16px !important;
    margin: 0 !important;
}

/* Input area styling */
#chat-body .gr-textbox {
    border: 1px solid #e5e7eb !important;
    border-radius: 0 0 12px 12px !important;
    background-color: white !important;
    padding: 12px 16px !important;
    font-size: 14px !important;
    margin: 0 !important;
}

#chat-body .gr-textbox:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
    outline: none !important;
}

/* Animation for show/hide */
#chat-body {
    animation: slideUp 0.3s ease-out !important;
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Mobile responsiveness */
@media (max-width: 768px) {
    #chat-container {
        width: 90% !important;
        right: 5% !important;
        left: 5% !important;
    }
}
"""