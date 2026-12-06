import os
import streamlit as st
from groq import Groq

APP_TITLE = "My AI Helper"
MODEL = "openai/gpt-oss-20b"

st.set_page_config(page_title=APP_TITLE)
st.title(APP_TITLE)

task = st.radio(
    "What would you like to do?",
    ["Summarize", "Translate", "Write"],
    horizontal=True,
)

user_text = st.text_area("Enter your text here:", height=160)

if st.button("Go"):
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        st.error("Missing GROQ_API_KEY. Please add it in your settings before running the app.")
    elif not user_text.strip():
        st.warning("Please type something in the box first.")
    else:
        instructions = {
            "Summarize": "Summarize the following text clearly and briefly.",
            "Translate": "Translate the following text into clear, natural English (or into Hindi if it is already in English).",
            "Write": "Write a helpful, clear response based on the following request.",
        }

        try:
            client = Groq(api_key=api_key)
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": instructions[task]},
                    {"role": "user", "content": user_text.strip()},
                ],
            )
            answer = response.choices[0].message.content
            st.subheader("Answer")
            st.write(answer)
        except Exception:
            st.error("Something went wrong while talking to the AI. Please check your key or try again in a moment.")
