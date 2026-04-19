# AI Strategy Planner

A professional web-based AI planner for strategic networking and conversation preparation.

## Features

- **Networking Opportunity Identification**: Analyzes your profile, goals, and industry to suggest high-value networking activities.
- **Chat Simulation**: Simulates conversations with professional contacts to help you practice outreach and follow-up.
- **Modern Web UI**: Clean, responsive, and intuitive user interface built with Flask, HTML5, CSS3, and JavaScript.
- **Local Fallback**: Works without API keys (uses local simulations) or enhanced with OpenAI for AI-powered responses.

## Setup

1. Create a Python environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Set your OpenAI API key for AI-powered responses:
   ```bash
   set OPENAI_API_KEY=your_api_key_here
   ```

4. Run the web app:
   ```bash
   python app_web.py
   ```

   Or use the helper script to start the app automatically:
   ```powershell
   .\run_flask.bat
   ```

5. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
AI planner/
├── app_web.py          # Flask backend
├── planner.py          # Core planning logic
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Main web interface
└── static/
    ├── css/
    │   └── style.css   # Modern styling
    └── js/
        └── app.js      # Frontend interactivity
```

## How to Use

1. **Fill out your profile**: Enter your name, industry, focus area, target role, and networking goals.
2. **Generate strategy**: Click "Generate Strategy" to receive personalized networking suggestions.
3. **Simulate conversations**: Practice conversations with simulated professional contacts using different tones.
4. **Iterate**: Experiment with different scenarios and refine your networking approach.

## Notes

- If `OPENAI_API_KEY` is not provided, the app uses local fallback simulations.
- For AI-powered responses, set your OpenAI API key before running the app.
- The app runs locally on `http://localhost:5000` and does not require internet access for basic functionality.
