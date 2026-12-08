"""Compatibility snapshot of the original EdgeMind Streamlit demo.

The maintained application is app.py. Keep this file only as a reference;
new UI changes should be made in app.py, not duplicated here.
"""
import streamlit as st

from chatbot_engine import chatbot_response

st.set_page_config(page_title="EdgeMind | Backup Demo", page_icon="🤖", layout="centered")
st.title("EdgeMind — Backup Demo")
st.warning("Backup/reference UI. Run software/chatbot/app.py for the maintained demo.")
prompt = st.chat_input("Enter a supported demo command…")
if prompt:
    st.write(chatbot_response(prompt))
