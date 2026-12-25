from pathlib import Path
import streamlit as st
from google import genai

st.set_page_config(page_title="Rofi AI", page_icon="✨")
st.title("✨ Rofi")
st.caption("உங்க friendly AI assistant")

if "chat" not in st.session_state:
    f = Path(__file__).with_name("mykey.txt")
    if not f.exists():
        f = Path(__file__).with_name("my key.txt")
    key = f.read_text(encoding="utf-8-sig").strip() if f.exists() else st.secrets["GEMINI_API_KEY"]
    st.session_state.client = genai.Client(api_key=key)
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-3.5-flash-lite",
        config={"system_instruction": "Your name is Rofi. You are a friendly, helpful AI assistant created by Aysha. Reply in the user's language, simply and clearly."},
    )
    st.session_state.messages = []

for role, text in st.session_state.messages:
    st.chat_message(role).write(text)

question = st.chat_input("Rofi-கிட்ட கேளுங்க...")

if question:
    st.chat_message("user").write(question)
    try:
        answer = st.session_state.chat.send_message(question).text
        st.chat_message("assistant").write(answer)
        st.session_state.messages += [("user", question), ("assistant", answer)]
    except Exception as e:
        st.error(f"Error: {e}")