"""EdgeMind laptop demo UI.

The current response backend is deterministic and rule-based. It is not an
LLM and does not perform on-device inference.
"""
import streamlit as st

from chatbot_engine import chatbot_response

st.set_page_config(page_title="EdgeMind | Local Prototype", page_icon="🤖", layout="centered")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("🤖 EdgeMind")
    st.caption("ESP32-S3 edge-processing research prototype")
    st.divider()
    st.subheader("Component status")
    st.success("Laptop chat UI: running")
    st.info("Response backend: rule-based demo")
    st.warning("ESP32-S3: not connected / not verified")
    st.warning("TinyML model: not integrated")
    st.caption("The current chatbot does not load a trained model.")
    st.divider()
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption("Vishvakarma Awards 2026–27")

st.title("EdgeMind")
st.caption("Laptop-side software prototype · Not a trained AI assistant")
st.info(
    "This interface currently demonstrates local chat UI and basic commands. "
    "Generative AI, microphone inference and ESP32 integration are separate "
    "development tasks and are not represented as complete here."
)

if not st.session_state.messages:
    with st.chat_message("assistant", avatar="🤖"):
        st.write("Hello! I am the EdgeMind software demo. Type **help** to see supported commands.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Enter a supported demo command…")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    try:
        answer = chatbot_response(prompt)
    except (TypeError, ValueError) as exc:
        answer = f"Input error: {exc}"
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()
