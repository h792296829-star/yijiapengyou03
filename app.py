
import streamlit as st

st.title("Friends Rule Chat")

st.write("Simple rule-based chat demo (no API needed).")

msg = st.text_input("Say something")

if msg:
    m = msg.lower()
    if "hello" in m or "hi" in m:
        st.write("Friend: Hey! Nice to see you.")
    elif "sad" in m:
        st.write("Friend: I'm here for you. Want to talk about it?")
    elif "happy" in m:
        st.write("Friend: That's awesome! Tell me more.")
    else:
        st.write("Friend: Interesting. Tell me more.")
