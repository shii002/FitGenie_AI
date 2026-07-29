
import streamlit as st
from utils.style import load_css

st.set_page_config(
    page_title="Profile",
    page_icon="👤",
    layout="wide"
)

load_css()

st.title("👤 My Fitness Profile")

st.write("Fill in your details to calculate your health metrics.")

st.divider()

col1, col2 = st.columns(2)

with col1:

    name = st.text_input("Full Name")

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

with col2:

    height = st.number_input(
        "Height (m)",
        1.0,
        2.5,
        1.70
    )

    weight = st.number_input(
        "Weight (kg)",
        30.0,
        200.0,
        60.0
    )

    goal = st.selectbox(
        "Fitness Goal",
        [
            "Weight Loss",
            "Muscle Gain",
            "Maintain Fitness"
        ]
    )

st.divider()

# -----------------------------
# Calculations
# -----------------------------

bmi = weight / (height ** 2)

if gender == "Male":
    bmr = 10 * weight + 6.25 * (height * 100) - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * (height * 100) - 5 * age - 161

maintenance = bmr * 1.55
water = weight * 35

if bmi < 18.5:
    status = "Underweight"
elif bmi < 25:
    status = "Normal"
elif bmi < 30:
    status = "Overweight"
else:
    status = "Obese"

st.subheader("📊 Health Dashboard")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("BMI", f"{bmi:.2f}")

with c2:
    st.metric("Status", status)

with c3:
    st.metric("BMR", f"{bmr:.0f} kcal")

with c4:
    st.metric("Water", f"{water/1000:.1f} L")

st.divider()

st.subheader("🔥 Daily Calorie Recommendation")

if goal == "Weight Loss":
    calories = maintenance - 500

elif goal == "Muscle Gain":
    calories = maintenance + 300

else:
    calories = maintenance

st.success(f"Recommended Daily Calories: **{calories:.0f} kcal/day**")

st.info(
    f"""
👤 Name: {name if name else 'Not Entered'}

🎯 Goal: {goal}

💧 Water Intake: {water/1000:.1f} L/day

😴 Sleep Recommendation: 7–9 Hours

🚶 Daily Steps: 8,000–10,000
"""
)