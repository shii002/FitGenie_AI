import streamlit as st
import pandas as pd
from utils.style import load_css

load_css()
st.title("🥗 Diet Recommendation")

food_df = pd.read_csv("FOOD-DATA-GROUP1.csv")

food_df = food_df.loc[:, ~food_df.columns.str.contains("^Unnamed")]

st.success("Dataset Loaded Successfully ✅")
search_food = st.text_input("🔍 Search Food")

if search_food:
    food_df = food_df[
        food_df["food"].str.contains(search_food, case=False, na=False)
    ]
goal = st.selectbox(
    "🎯 Select Your Goal",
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
if st.button("🍽️ Recommend Food"):

   if goal == "Weight Loss":

    result = food_df[
        (food_df["Caloric Value"] <= 200) &
        (food_df["Protein"] >= 10) &
        (food_df["Dietary Fiber"] >= 3) &
        (food_df["Sugars"] <= 10)
    ].sort_values(
        by="Protein",
        ascending=False
    )

elif goal == "Muscle Gain":

    result = food_df[
        (food_df["Protein"] >= 15) &
        (food_df["Caloric Value"] >= 200) &
        (food_df["Carbohydrates"] >= 20)
    ].sort_values(
        by="Protein",
        ascending=False
    )

else:

    result = food_df[
        (food_df["Caloric Value"].between(150,350)) &
        (food_df["Protein"] >= 5) &
        (food_df["Nutrition Density"] >= 50)
    ].sort_values(
        by="Nutrition Density",
        ascending=False
    )
    col1, col2, col3, col4 = st.columns(4)

    with col1:
     st.metric(
        "🔥 Avg Calories",
        round(result["Caloric Value"].mean(),1)
    )

    with col2:
     st.metric(
        "💪 Avg Protein",
        round(result["Protein"].mean(),1)
    )

    with col3:
     st.metric(
        "🌾 Avg Fiber",
        round(result["Dietary Fiber"].mean(),1)
    )

    with col4:
     st.metric(
        "⭐ Nutrition",
        round(result["Nutrition Density"].mean(),1)
    )
    st.subheader("🥗 Recommended Foods")

    st.dataframe(
        result[[
    "food",
    "Caloric Value",
    "Protein",
    "Carbohydrates",
    "Fat",
    "Dietary Fiber"
]].head(10)
    )
    st.success("Recommendation Generated Successfully!")
    if not result.empty:

     selected_food = st.selectbox(
        "🍎 Select Food to View Details",
        result["food"]
    )

    food_info = result[result["food"] == selected_food].iloc[0]

    st.subheader("📋 Nutrition Details")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"🔥 Calories: {food_info['Caloric Value']}")
        st.write(f"💪 Protein: {food_info['Protein']} g")
        st.write(f"🥖 Carbs: {food_info['Carbohydrates']} g")
        st.write(f"🧈 Fat: {food_info['Fat']} g")
        st.write(f"🌾 Fiber: {food_info['Dietary Fiber']} g")

    with col2:
        st.write(f"🍬 Sugar: {food_info['Sugars']} g")
        st.write(f"🧂 Sodium: {food_info['Sodium']} mg")
        st.write(f"💧 Water: {food_info['Water']} g")
        st.write(f"⭐ Nutrition Density: {food_info['Nutrition Density']}")