import streamlit as st
import time
import random

# Page config
st.set_page_config(page_title="A Message for You ❤️", page_icon="❤️")

# Title
st.title("Motti... 💌")

st.write("Click the button below 👇")

# Button interaction
if st.button("Click me 😊"):

    # Suspense effect
    with st.spinner("Thinking of something to say..."):
        time.sleep(2)

    st.write("Okay... here it goes...")

    time.sleep(1)

    st.write("I just wanted to tell you that...")

    time.sleep(1.5)

    # Big reveal
    st.success("I LOVE YOU ❤️")

    # Extra cute messages
    messages = [
        "Shabbat Shalom 🔯",
        "Good Shabbos 🇮🇱",
        "Hope you had a great Chag 💥",
        "See you soon 💗"
    ]

    st.write(random.choice(messages))

    # Balloons for dramatic effect
    st.balloons()

# Optional footer
st.markdown("---")
st.caption("Made by Ella 💖")