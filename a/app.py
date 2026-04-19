import os
import streamlit as st
from planner import identify_networking_opportunities, simulate_conversation


def main():
    st.set_page_config(page_title="AI Strategy Planner", page_icon="🤖")
    st.title("AI Strategy Planner")
    st.write("Build stronger networking plans and practice conversations with a simulated chatbot.")

    with st.form("strategy_form"):
        name = st.text_input("Your name")
        industry = st.selectbox("Industry", ["Technology", "Finance", "Healthcare", "Education", "Consulting", "Other"])
        focus_area = st.text_input("Focus area", value="growth strategy")
        desired_role = st.text_input("Target role or connection type", value="product leader")
        priority = st.text_input("Networking priority", value="finding new collaborators")
        goals = st.text_area("What are your main goals?", value="Expand my professional network and identify partnership opportunities.")
        submit = st.form_submit_button("Generate strategy")

    if submit:
        profile = {
            "industry": industry,
            "focus_area": focus_area,
            "desired_role": desired_role,
            "priority": priority,
        }
        st.subheader("Suggested Networking Opportunities")
        suggestions = identify_networking_opportunities(profile, goals)
        for idx, suggestion in enumerate(suggestions, start=1):
            st.markdown(f"**{idx}.** {suggestion}")

    st.sidebar.header("Conversation Simulator")
    topic = st.sidebar.text_input("Conversation topic", value="strategic partnerships")
    role = st.sidebar.text_input("Connection role", value="investor")
    style = st.sidebar.selectbox("Tone", ["friendly", "confident", "collaborative"])

    if st.sidebar.button("Simulate Chat"):
        st.sidebar.write(simulate_conversation(topic, role, style))

    if os.environ.get("OPENAI_API_KEY"):
        st.info("OpenAI API key detected. The app can generate AI-powered simulations.")
    else:
        st.warning("No OpenAI API key found. The app will use a local fallback for conversation simulation.")


if __name__ == "__main__":
    main()
