import streamlit as st

st.title("🎈 YES! IT WORKS!")
st.write("You have full control now 🚀")

name = st.text_input("Type your name to test")
if name:
    st.success(f"Perfect {name}! The mixing grader is coming in 30 seconds!")

st.balloons()