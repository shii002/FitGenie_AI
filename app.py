import streamlit as st
import joblib
import pandas as pd

food_df = pd.read_csv("FOOD-DATA-GROUP1.csv")
food_df = food_df.loc[:, ~food_df.columns.str.contains("^Unnamed")]
model = joblib.load("calorie_prediction_model.pkl")
st.set_page_config(
    page_title="FitGenie AI",
    page_icon="💪",
    layout="wide"
)
with st.sidebar:
    st.title("💪 FitGenie AI")
    st.markdown("---")

    st.info("""
    AI-Powered Personalized
    Workout & Diet
    Recommendation System
    """)

    st.markdown("---")

st.title("💪 FitGenie AI")
st.subheader("AI-Powered Personalized Workout & Diet Recommendation System")

st.write("Welcome to FitGenie AI 🚀")
st.header("Enter Your Details")

age = st.number_input("Age", min_value=18, max_value=80, value=21)

gender = st.selectbox("Gender", ["Male", "Female"])

weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=60.0)

height = st.number_input("Height (m)", min_value=1.0, max_value=2.5, value=1.70)

max_bpm = st.number_input("Max BPM", min_value=80, max_value=220, value=180)

avg_bpm = st.number_input("Average BPM", min_value=60, max_value=200, value=120)

rest_bpm = st.number_input("Resting BPM", min_value=40, max_value=120, value=70)

duration = st.number_input("Workout Duration (hours)", min_value=0.5, max_value=5.0, value=1.0)

frequency = st.slider("Workout Frequency (days/week)", 1, 7, 3)
goal = st.selectbox(
    "🎯 Fitness Goal",
    [
        "Weight Loss",
        "Muscle Gain",
        "Maintain Weight"
    ]
)

diet = st.selectbox(
    "🥗 Diet Preference",
    [
        "Vegetarian",
        "Non-Vegetarian",
        "Vegan"
    ]
)
experience = st.selectbox(
    "Experience Level",
    [1, 2, 3]
)
bmi = weight / (height ** 2)
gender_map = {
    "Female": 0,
    "Male": 1
}
st.write(f"### Your BMI: {bmi:.2f}")


if st.button("🚀 Generate My Fitness Plan"):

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

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="🔥 Calories Burned",
            value=f"{prediction[0]:.0f} kcal"
        )

    with col2:
        st.metric(
            label="📊 BMI",
            value=f"{bmi:.2f}"
        )
   