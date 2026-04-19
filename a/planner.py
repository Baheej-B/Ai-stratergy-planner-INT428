import os
import random

try:
    import openai
except ImportError:
    openai = None


def identify_networking_opportunities(profile: dict, goals: str) -> list:
    """Return a set of tailored networking suggestions."""
    base_opportunities = [
        f"Join a {profile['industry']} mastermind group",
        f"Attend an industry meetup or conference focused on {profile['focus_area']}",
        f"Connect with alumni or peers working in {profile['desired_role']}",
        "Offer to collaborate on a short case study or project",
        "Request informational interviews with leaders in your target function"
    ]

    priority = profile.get('priority', 'strengthening your professional network')
    suggestions = [f"{opportunity} to support {priority}." for opportunity in base_opportunities]

    if "startup" in profile['industry'].lower():
        suggestions.append("Explore pitch events or demo days where founders and investors meet.")
    if "corporate" in profile['industry'].lower():
        suggestions.append("Attend corporate innovation or leadership roundtables.")

    return suggestions


def simulate_conversation(topic: str, role: str, style: str = "friendly") -> str:
    """Simulate a brief conversation exchange for practice."""
    opening = f"Hi, I'm preparing to talk with someone about {topic} in a {role} context."
    prompts = [
        f"Ask a thoughtful icebreaker about {topic}.",
        f"Share a concise personal value proposition for a {role} conversation.",
        f"Propose a next step or follow-up for the connection."
    ]

    if openai and os.environ.get("OPENAI_API_KEY"):
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You simulate a professional networking conversation."},
                {"role": "user", "content": f"{opening} Please generate a realistic conversation simulation with {style} tone and include suggested next steps."}
            ],
            max_tokens=220
        )
        return response.choices[0].message.content.strip()

    # Local fallback if OpenAI is not configured
    simulated_lines = [
        "Hi there, it’s great to connect. I noticed your work in {topic}, and I wanted to learn more about how you tackle related challenges.",
        "I’m focusing on {topic} within {role}, and I’m curious about the tools and process you’ve found most effective.",
        "Would you be open to a short follow-up chat or quick project review in the next two weeks?"
    ]
    return "\n".join(line.format(topic=topic, role=role))
