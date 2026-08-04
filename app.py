import streamlit as st
from utils.style import load_css
from utils.auth import login, logout
from utils.auth import login

if not login():
    st.stop()
# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="FitGenie AI",
    page_icon="🏋️ ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- Load CSS ----------------
load_css()
if not login():
    st.stop()
# ---------------- Sidebar ----------------
with st.sidebar:
    st.title("🏋️ FitGenie AI ")
    st.markdown("---")

    st.success("🔥 Calories Prediction")
    st.success("🥗 Diet Recommendation")
    st.success("🤖 AI Fitness Coach")
    st.success("📄 PDF Report")

    st.markdown("---")
    st.info("Built using Machine Learning + Google Gemini AI")
logout()
# ---------------- Home Page ----------------
st.title("💪 FitGenie AI")

st.subheader("AI-Powered Personalized Workout & Diet Recommendation System")

st.markdown("""
Welcome to **FitGenie AI** 🚀

This application helps you achieve your fitness goals using **Machine Learning** and **Google Gemini AI**.

### ✨ Features
- 🔥 Predict Calories Burned
- 🏋️ Personalized Workout Plan
- 🥗 Smart Diet Recommendation
- 🤖 AI Fitness Coach
- 📄 Download Fitness Report (PDF)

### 📌 How to Use
1. Open **Prediction** from the sidebar.
2. Enter your fitness details.
3. Click **Generate My Fitness Plan**.
4. Get your personalized workout & diet plan.
5. Download your PDF report.

---
Made with ❤️ using **Streamlit, Scikit-learn & Google Gemini AI**
""")