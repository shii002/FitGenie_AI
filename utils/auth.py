import streamlit as st

USERNAME = "admin"
PASSWORD = "fitgenie123"

def login():

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        return True

    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == USERNAME and password == PASSWORD:
            st.session_state.logged_in = True
            st.rerun()

        else:
            st.error("Invalid Username or Password")

    return False


def logout():

    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()