import streamlit as st

secret = 67

st.title("🎮 Jid Jay's Guess the Number Game")
st.write("Created by Jid Jay")
st.write("Guess the number from 1 to 100")

guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

if st.button("Guess"):
    if guess == secret:
        st.success("🎉 Correct!")
    elif guess < secret:
        st.warning("⬇️ Too low! Try again.")
    else:
        st.warning("⬆️ Too high! Try again.")
