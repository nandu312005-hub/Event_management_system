import streamlit as st
from database import view_bookings

def dashboard():

    st.header("Employee Dashboard")

    bookings = view_bookings()

    for b in bookings:

        st.write("Customer:",b[1])
        st.write("Event ID:",b[2])
        st.write("Contact:",b[3])
        st.write("Payment:",b[4])
        st.write("------------")