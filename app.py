import streamlit as st
import engine  # This automatically imports your engine.py backend logic

# Set up clean professional page tab configurations
st.set_page_config(page_title="AI Startup Builder Portfolio", page_icon="🧠", layout="centered")

# Visual Top UI Design
st.title("🧠 AI Startup Builder Agent")
st.subheader("(Pipeline Version)")
st.write("Transforming raw ideas into technical MVPs, technical stacks, cost estimates, and full operational roadmaps.")

# The interactive user input block
user_idea = st.text_input("Enter your startup idea:", placeholder="e.g., panaflax printing")

# Button handling mechanism
if st.button("Generate Plan"):
    if user_idea:
        # User feedback notification while background thread calls Gemini API
        with st.spinner("Activating automated pipelines... Querying Gemini Engine..."):
            
            # Execute backend function
            ai_response = engine.generate_startup_plan(user_idea)
            
            # Display output safely inside the Streamlit user view
            st.markdown("---")
            st.markdown(ai_response)
    else:
        st.warning("Please enter a startup idea first!")
# app.py (Ya jo bhi aapki main Streamlit file hai)
import streamlit as st

# Sabse upar engine.py se function ko import karein
from engine import generate_business_plan

st.title("AI Startup Builder Portfolio")

# User input field
user_idea = st.text_input("Enter your startup idea:", placeholder="e.g., panaflax printing")

# Button click logic
if st.button("Generate Plan"):
    if user_idea:
        with st.spinner("Generating your custom business plan..."):
            
            # engine.py wale function ko call kiya aur result variable mein save kiya
            plan_output = generate_business_plan(user_idea)
            
            # Output ko web page par display kar diya
            st.success("Plan Generated Successfully!")
            st.markdown(plan_output)
    else:
        st.warning("Please enter an idea first!")        