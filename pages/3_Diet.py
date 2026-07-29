import streamlit as st
import pandas as pd
from utils.style import load_css

load_css()
st.title("🥗 Diet Recommendation")

food_df = pd.read_csv("FOOD-DATA-GROUP1.csv")

food_df = food_df.loc[:, ~food_df.columns.str.contains("^Unnamed")]

st.success("Dataset Loaded Successfully ✅")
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
            (food_df["Caloric Value"] < 150) &
            (food_df["Fat"] < 5)
        ]

    elif goal == "Muscle Gain":

        result = food_df[
            (food_df["Protein"] > 15)
        ].sort_values(
            by="Protein",
            ascending=False
        )

    else:

        result = food_df[
            (food_df["Caloric Value"] >= 150) &
            (food_df["Protein"] >= 5)
        ]

    st.subheader("🥗 Recommended Foods")

    st.dataframe(
        result[[
            "food",
            "Caloric Value",
            "Protein",
            "Fat"
        ]].head(10)
    )
    st.success("Recommendation Generated Successfully!")