import streamlit as st
import joblib

from utils.style import load_css
from utils.gemini import generate_fitness_plan
from utils.pdf_generator import generate_pdf

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="FitGenie AI",
    page_icon="💪",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("calorie_prediction_model.pkl")

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("💪 FitGenie AI")

    st.markdown("---")

    st.success("🔥 Calories Prediction")
    st.success("🥗 AI Diet Plan")
    st.success("🤖 AI Fitness Coach")
    st.success("📄 PDF Report")

    st.markdown("---")

    st.info("""
Powered by

• Machine Learning
• Google Gemini AI
• Streamlit
""")

# -----------------------------
# Hero Section
# -----------------------------
st.title("💪 FitGenie AI")

st.subheader("AI-Powered Personalized Workout & Diet Recommendation System")

st.write(
    "Enter your details below to receive calorie prediction, "
    "AI workout recommendations, personalized diet plans and "
    "downloadable PDF reports."
)

st.divider()

# -----------------------------
# User Inputs
# -----------------------------
with st.form("fitness_form"):

    left, right = st.columns(2)

    with left:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=80,
            value=21
        )

        weight = st.number_input(
            "Weight (kg)",
            min_value=30.0,
            max_value=200.0,
            value=60.0
        )

        max_bpm = st.number_input(
            "Max BPM",
            min_value=80,
            max_value=220,
            value=180
        )

        rest_bpm = st.number_input(
            "Resting BPM",
            min_value=40,
            max_value=120,
            value=70
        )

        goal = st.selectbox(
            "🎯 Fitness Goal",
            [
                "Weight Loss",
                "Muscle Gain",
                "Maintain Fitness"
            ]
        )

    with right:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        height = st.number_input(
            "Height (m)",
            min_value=1.0,
            max_value=2.5,
            value=1.70
        )

        avg_bpm = st.number_input(
            "Average BPM",
            min_value=60,
            max_value=200,
            value=120
        )

        duration = st.number_input(
            "Workout Duration (hours)",
            min_value=0.5,
            max_value=5.0,
            value=1.0
        )

        diet = st.selectbox(
            "🥗 Diet Preference",
            [
                "Vegetarian",
                "Non-Vegetarian",
                "Vegan"
            ]
        )

    frequency = st.slider(
        "Workout Frequency (Days / Week)",
        1,
        7,
        3
    )

    experience = st.selectbox(
        "Experience Level",
        [1, 2, 3]
    )

    bmi = weight / (height ** 2)

    st.info(f"📊 BMI : **{bmi:.2f}**")

    submitted = st.form_submit_button(
        "🚀 Generate My Fitness Plan"
    )

gender_map = {
    "Female": 0,
    "Male": 1
}
# -----------------------------
# Prediction
# -----------------------------
if submitted:

    gender_value = gender_map[gender]

    input_data = [[
        age,
        gender_value,
        weight,
        height,
        max_bpm,
        avg_bpm,
        rest_bpm,
        duration,
        frequency,
        experience,
        bmi
    ]]

    prediction = model.predict(input_data)

    st.divider()

    st.subheader("📊 Prediction Results")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "🔥 Calories Burned",
            f"{prediction[0]:.0f} kcal"
        )

    with c2:
        st.metric(
            "📊 BMI",
            f"{bmi:.2f}"
        )

    with c3:
        st.metric(
            "🎯 Goal",
            goal
        )

    prompt = f"""
You are a certified fitness coach.

Create a personalized 7-day fitness plan.

User Details:

Age: {age}
Gender: {gender}
Weight: {weight} kg
Height: {height} m
BMI: {bmi:.2f}
Predicted Calories Burned: {prediction[0]:.0f} kcal
Fitness Goal: {goal}
Diet Preference: {diet}
Workout Frequency: {frequency} days/week
Experience Level: {experience}

Generate:

1. 7-Day Workout Plan
2. 7-Day Diet Plan
3. Water Intake Recommendation
4. Sleep Recommendation
5. Recovery Tips

Use proper Markdown headings and bullet points.
"""

    with st.spinner("🤖 AI is creating your personalized fitness plan..."):
        ai_plan = generate_fitness_plan(prompt)

        st.success("✅ Your personalized fitness plan is ready!")

        st.divider()

        st.subheader("🤖 AI Fitness Coach")

        st.markdown(ai_plan)
    # -----------------------------
# Fitness Summary
# -----------------------------
    st.divider()

    st.subheader("📋 Fitness Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
     st.info(f"""
🎯 **Goal**

{goal}
""")

    with col2:
     st.info(f"""
🥗 **Diet**

    {diet}
""")

    with col3:
     st.info(f"""
🏋️ **Workout**

    {frequency} Days / Week
""")

# -----------------------------
# Generate PDF
# -----------------------------
    generate_pdf(
    age=age,
    gender=gender,
    weight=weight,
    bmi=bmi,
    calories=prediction[0],
    goal=goal,
    diet=diet,
    ai_plan=ai_plan
)

    st.success("📄 Your fitness report is ready!")

    with open("Fitness_Report.pdf", "rb") as pdf_file:
        st.download_button(
        label="📥 Download Fitness Report",
        data=pdf_file,
        file_name="Fitness_Report.pdf",
        mime="application/pdf"
    )