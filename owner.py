import streamlit as st
from database import add_event,total_revenue

def dashboard():

    st.header("Owner Dashboard")

    revenue = total_revenue()

    st.metric("Total Revenue",revenue)

    name = st.text_input("Event Name")
    date = st.date_input("Date")
    location = st.text_input("Location")
    price = st.number_input("Price")

    image = st.file_uploader("Upload Image")

    if st.button("Add Event"):

        path = "images/"+image.name

        with open(path,"wb") as f:
            f.write(image.getbuffer())

        add_event(name,date,location,price,path)

        st.success("Event Added")