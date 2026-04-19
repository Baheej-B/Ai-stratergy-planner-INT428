// Check API status on page load
document.addEventListener('DOMContentLoaded', () => {
    checkAPIStatus();
    setupFormHandlers();
});

// Check if OpenAI API is configured
async function checkAPIStatus() {
    try {
        const response = await fetch('/api/check-api');
        const data = await response.json();
        
        const statusElement = document.getElementById('api-status');
        if (data.has_api_key) {
            statusElement.textContent = '✓ OpenAI API Connected';
            statusElement.classList.add('active');
        } else {
            statusElement.textContent = '⚠ Using Local Fallback';
            statusElement.classList.add('inactive');
        }
    } catch (error) {
        console.error('Error checking API status:', error);
    }
}

// Setup form handlers
function setupFormHandlers() {
    // Strategy form
    const strategyForm = document.getElementById('strategy-form');
    strategyForm.addEventListener('submit', handleStrategySubmit);

    // Simulate button
    const simulateBtn = document.getElementById('simulate-btn');
    simulateBtn.addEventListener('click', handleSimulate);
}

// Handle strategy form submission
async function handleStrategySubmit(e) {
    e.preventDefault();

    const formData = {
        name: document.getElementById('name').value,
        industry: document.getElementById('industry').value,
        focus_area: document.getElementById('focus-area').value,
        desired_role: document.getElementById('desired-role').value,
        priority: document.getElementById('priority').value,
        goals: document.getElementById('goals').value,
    };

    // Show loading, hide results/errors
    showElement('loading');
    hideElement('results');
    hideElement('error');

    try {
        const response = await fetch('/api/strategy', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData),
        });

        const data = await response.json();

        if (data.success) {
            displaySuggestions(data.suggestions);
            hideElement('loading');
            showElement('results');
            scrollToElement('results');
        } else {
            showError('error', 'Failed to generate strategy: ' + data.error);
            hideElement('loading');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('error', 'An error occurred. Please try again.');
        hideElement('loading');
    }
}

// Display networking suggestions
function displaySuggestions(suggestions) {
    const suggestionsList = document.getElementById('suggestions');
    suggestionsList.innerHTML = '';

    suggestions.forEach((suggestion, index) => {
        const item = document.createElement('div');
        item.className = 'suggestion-item';
        item.style.animationDelay = `${index * 0.1}s`;
        item.textContent = suggestion;
        suggestionsList.appendChild(item);
    });
}

// Handle conversation simulation
async function handleSimulate() {
    const topic = document.getElementById('sim-topic').value;
    const role = document.getElementById('sim-role').value;
    const style = document.getElementById('sim-style').value;

    if (!topic || !role) {
        showError('sim-error', 'Please fill in all fields.');
        return;
    }

    // Show loading, hide results/errors
    showElement('sim-loading');
    hideElement('conversation-result');
    hideElement('sim-error');

    try {
        const response = await fetch('/api/simulate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ topic, role, style }),
        });

        const data = await response.json();

        if (data.success) {
            displayConversation(data.conversation);
            hideElement('sim-loading');
            showElement('conversation-result');
            scrollToElement('conversation-result');
        } else {
            showError('sim-error', 'Failed to simulate conversation: ' + data.error);
            hideElement('sim-loading');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('sim-error', 'An error occurred. Please try again.');
        hideElement('sim-loading');
    }
}

// Display conversation
function displayConversation(conversation) {
    const conversationContent = document.getElementById('conversation-content');
    conversationContent.textContent = conversation;
}

// Helper functions
function showElement(id) {
    const element = document.getElementById(id);
    if (element) {
        element.classList.remove('hidden');
    }
}

function hideElement(id) {
    const element = document.getElementById(id);
    if (element) {
        element.classList.add('hidden');
    }
}

function showError(id, message) {
    const errorElement = document.getElementById(id);
    if (errorElement) {
        errorElement.textContent = message;
        errorElement.classList.remove('hidden');
    }
}

function scrollToElement(id) {
    const element = document.getElementById(id);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}
