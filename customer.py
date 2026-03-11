import streamlit as st
from database import view_events, book_event

def dashboard():

    st.header("Customer Dashboard")

    events = view_events()

    # Show events
    for event in events:
        st.image(event[5], width=300)
        st.write("Event:", event[1])
        st.write("Date:", event[2])
        st.write("Location:", event[3])
        st.write("Price:", event[4])
        st.divider()

    st.subheader("Book Event")

    # Event selection
    event_names = [event[1] for event in events]

    selected_event = st.selectbox("Select Event", event_names)

    price_per_customer = 500

    num_customers = st.number_input("Number of Customers", min_value=1)

    contact = st.text_input("Contact Number")

    total_payment = price_per_customer * num_customers

    st.write("Total Payment: ₹", total_payment)

    if st.button("Book Event"):

        selected_event_data = None

        for event in events:
            if event[1] == selected_event:
                selected_event_data = event

        book_event(
            st.session_state.username,
            selected_event_data[0],
            contact,
            total_payment
        )

        st.success("Booking Successful")