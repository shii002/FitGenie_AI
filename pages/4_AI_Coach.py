import random
import streamlit as st

from utils.gemini import generate_fitness_plan
from utils.style import load_css

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="AI Fitness Coach",
    page_icon="🤖",
    layout="wide"
)

load_css()

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Title
# -----------------------------
st.title("🤖 AI Fitness Coach")

st.write(
    "Chat with your personal AI Fitness Coach and get personalized fitness guidance."
)

st.divider()

# -----------------------------
# User Details
# -----------------------------
col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        18,
        80,
        21
    )

    gender = st.selectbox(
        "Gender",
        [
            "Male",
            "Female"
        ]
    )

    height = st.number_input(
        "Height (m)",
        1.0,
        2.5,
        1.70
    )

    goal = st.selectbox(
        "Fitness Goal",
        [
            "Weight Loss",
            "Muscle Gain",
            "Maintain Fitness",
            "Fat Loss",
            "Strength"
        ]
    )

    workout_place = st.selectbox(
        "Workout Location",
        [
            "Home",
            "Gym",
            "Outdoor"
        ]
    )

with col2:

    weight = st.number_input(
        "Weight (kg)",
        30.0,
        200.0,
        60.0
    )

    diet = st.selectbox(
        "Diet Preference",
        [
            "Vegetarian",
            "Non-Vegetarian",
            "Vegan"
        ]
    )

    workout_time = st.selectbox(
        "Workout Time",
        [
            "15 Minutes",
            "30 Minutes",
            "45 Minutes",
            "60 Minutes"
        ]
    )

    injury = st.selectbox(
        "Any Injury?",
        [
            "None",
            "Knee Pain",
            "Back Pain",
            "Shoulder Pain",
            "Other"
        ]
    )

# -----------------------------
# BMI
# -----------------------------
bmi = weight / (height ** 2)

if bmi < 18.5:
    status = "Underweight"
elif bmi < 25:
    status = "Normal"
elif bmi < 30:
    status = "Overweight"
else:
    status = "Obese"

st.success(f"📊 BMI : {bmi:.2f} ({status})")

# -----------------------------
# Water Intake
# -----------------------------
water = weight * 35

st.info(f"💧 Recommended Water Intake : {water:.0f} ml/day")

# -----------------------------
# Motivation
# -----------------------------
quotes = [
    "Small progress is still progress.",
    "Discipline beats motivation.",
    "Stay consistent and trust the process.",
    "Your future self will thank you.",
    "Fitness is a journey, not a destination."
]

st.info(random.choice(quotes))

st.divider()

# -----------------------------
# Quick Questions
# -----------------------------
st.subheader("⚡ Quick Fitness Questions")

c1, c2, c3 = st.columns(3)

with c1:
    weight_loss = st.button("🔥 Weight Loss")

with c2:
    muscle = st.button("💪 Muscle Gain")

with c3:
    water_btn = st.button("💧 Water Intake")

quick_question = ""

if weight_loss:
    quick_question = "Give me healthy weight loss tips."

elif muscle:
    quick_question = "How can I gain muscle naturally?"

elif water_btn:
    quick_question = "How much water should I drink every day?"

# -----------------------------
# Chat History
# -----------------------------
st.subheader("💬 Conversation")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# Chat Input
# -----------------------------
question = st.chat_input("Ask your AI Fitness Coach...")

if quick_question:
    question = quick_question

# -----------------------------
# AI Response
# -----------------------------
if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    prompt = f"""
You are a certified fitness coach.

User Details

Age: {age}
Gender: {gender}
Height: {height} m
Weight: {weight} kg
BMI: {bmi:.2f}

Goal: {goal}

Workout Location: {workout_place}

Workout Time: {workout_time}

Diet Preference: {diet}

Injury: {injury}

User Question:

{question}

Provide:

- Practical advice
- Workout suggestions
- Diet guidance
- Motivation
- Safety precautions if needed

Use Markdown formatting.
"""

    with st.spinner("🤖 Thinking..."):
        answer = generate_fitness_plan(prompt)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        st.markdown(answer)

# -----------------------------
# Health Summary
# -----------------------------
st.divider()

st.subheader("📊 Health Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🎯 Goal", goal)

with col2:
    st.metric("🏋️ Workout", workout_place)

with col3:
    st.metric("🥗 Diet", diet)