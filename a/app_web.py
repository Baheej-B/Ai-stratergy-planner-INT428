from flask import Flask, render_template, request, jsonify
import os
from planner import identify_networking_opportunities, simulate_conversation

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/strategy', methods=['POST'])
def get_strategy():
    """Generate networking strategy based on user profile."""
    try:
        data = request.json
        
        profile = {
            "industry": data.get('industry'),
            "focus_area": data.get('focus_area'),
            "desired_role": data.get('desired_role'),
            "priority": data.get('priority'),
        }
        
        goals = data.get('goals')
        suggestions = identify_networking_opportunities(profile, goals)
        
        return jsonify({
            'success': True,
            'suggestions': suggestions
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/simulate', methods=['POST'])
def simulate():
    """Simulate a conversation."""
    try:
        data = request.json
        topic = data.get('topic')
        role = data.get('role')
        style = data.get('style', 'friendly')
        
        conversation = simulate_conversation(topic, role, style)
        
        return jsonify({
            'success': True,
            'conversation': conversation
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/check-api', methods=['GET'])
def check_api():
    """Check if OpenAI API key is configured."""
    has_key = bool(os.environ.get('OPENAI_API_KEY'))
    return jsonify({'has_api_key': has_key})

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='127.0.0.1')
