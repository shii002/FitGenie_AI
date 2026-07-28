import streamlit as st
from utils.gemini import generate_fitness_plan

st.title("🤖 AI Coach")

if st.button("Generate AI Plan"):
    prompt = """
    Create a beginner-friendly 7-day workout and diet plan.
    """

    result = generate_fitness_plan(prompt)

    st.write(result)