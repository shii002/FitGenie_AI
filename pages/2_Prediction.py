 

import streamlit as st
import joblib
from utils.gemini import generate_fitness_plan
model = joblib.load("calorie_prediction_model.pkl")

st.title("🔥 Calories Prediction")

age = st.number_input("Age", 18, 80, 21)

gender = st.selectbox("Gender", ["Male", "Female"])

weight = st.number_input("Weight (kg)", 30.0, 200.0, 60.0)

height = st.number_input("Height (m)", 1.0, 2.5, 1.70)

max_bpm = st.number_input("Max BPM", 80, 220, 180)

avg_bpm = st.number_input("Average BPM", 60, 200, 120)

rest_bpm = st.number_input("Resting BPM", 40, 120, 70)

duration = st.number_input("Workout Duration (hours)", 0.5, 5.0, 1.0)

frequency = st.slider("Workout Frequency", 1, 7, 3)

experience = st.selectbox("Experience Level", [1, 2, 3])

bmi = weight / (height ** 2)

gender_map = {
    "Female": 0,
    "Male": 1
}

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
        st.metric("🔥 Calories Burned", f"{prediction[0]:.0f} kcal")

    with col2:
        st.metric("📊 BMI", f"{bmi:.2f}")