# AI Strategy Planner

An early-stage AI planner for strategic networking and conversation preparation.

## Features

- **Networking Opportunity Identification**: Analyses your profile, goals, and industry to suggest high-value networking activities.
- **Chat Simulation**: Simulates a conversation with a professional contact to help you practice outreach and follow-up.
- **Interactive UI**: Built with Streamlit for fast iteration and easy use.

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

4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Notes

- If `OPENAI_API_KEY` is not provided, the app falls back to a local simulated planner and chatbot.
- The current implementation is a starting point for an AI-driven networking strategy tool.
