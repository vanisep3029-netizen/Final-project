import streamlit as st
st.title("Natyalaiya")
st.subheader("Welcome to Natyalaiya - School of Bharatham")
st.write("Bharatanatyam is an Indian classical dance form originating from Tamil Nadu, known for its intricate footwork, expressive hand gestures (mudras), and storytelling (abhinaya). Rooted in ancient Sanskrit performing arts texts like the Natya Shastra, it traditionally evolved from temple dance (Sadir) and was revived on modern stages in the 20th century, especially in Chennai and across Tamil Nadu.")
with st.form("registration_form"):
    name = st.text_input("Enter your Name")
    age = st.number_input("Enter your Age", min_value=3, max_value=100, step=1, value=None)
    
    # Submit button
    submitted = st.form_submit_button("Submit")
if submitted:
    if name and age:
        st.success(f"Welcome, **{name}**! Thank you for registering (Age: {age}).")
    else:
        st.warning("Please enter both your Name and Age before submitting.")
