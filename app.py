import streamlit as st
from database import check_user
import customer
import owner
import employee

st.title("Event Management System")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# LOGIN PAGE
if not st.session_state.logged_in:

    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        user = check_user(username, password)

        if user:

            st.session_state.logged_in = True
            st.session_state.role = user[3]
            st.session_state.username = username

            st.rerun()   # 🔥 THIS MOVES TO NEXT PAGE

        else:
            st.error("Invalid username or password")


# DASHBOARD PAGE
else:

    if st.session_state.role == "customer":
        customer.dashboard()

    elif st.session_state.role == "owner":
        owner.dashboard()

    elif st.session_state.role == "employee":
        employee.dashboard()