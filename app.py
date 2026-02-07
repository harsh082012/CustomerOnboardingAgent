from dotenv import load_dotenv
import streamlit as st

from document_loader import load_docs
from onboarding_agent import generate_onboarding_plan

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Customer Onboarding Agent",
    layout="centered"
)

# Title
st.title("🤖 Customer Onboarding Agent")
st.write("Upload product documentation and get a personalized onboarding plan.")

# User inputs
role = st.selectbox(
    "Your Role",
    ["Developer", "Manager", "Sales", "Student"]
)

experience = st.selectbox(
    "Experience Level",
    ["Beginner", "Intermediate", "Advanced"]
)

goal = st.text_input(
    "Your Goal",
    "Understand the product quickly"
)

doc_text = st.text_area(
    "Paste Product Documentation",
    height=220,
    placeholder="Paste product documentation here..."
)

# Action button
if st.button("Generate Onboarding Plan 🚀"):
    if not doc_text.strip():
        st.warning("⚠️ Please paste product documentation.")
    else:
        with st.spinner("Generating personalized onboarding plan..."):
            context = load_docs(doc_text)

            user_profile = {
                "role": role,
                "experience": experience,
                "goal": goal
            }

            result = generate_onboarding_plan(context, user_profile)

        st.success("✅ Personalized Onboarding Plan Ready!")
        st.markdown(result)

# Footer
st.markdown("---")
