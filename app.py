import os

import streamlit as st
from groq import Groq

# Easy-to-edit settings
APP_TITLE = "My AI Helper"
MODEL = "openai/gpt-oss-20b"

# Each task has its own instruction for the AI
TASKS = {
    "Summarize": "You summarize text. Give a short, clear summary in simple words.",
    "Translate": "You translate text into Hindi. Reply with the Hindi translation only.",
    "Write": "You write short, polite emails. Turn the user's notes into a ready-to-send email.",
}

st.title(APP_TITLE)

# Read the key from the environment. It is never written in this file.
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    st.error(
        "The GROQ_API_KEY is missing. Please add it in your Render settings "
        "(Environment tab) and redeploy the app."
    )
    st.stop()

task = st.radio("Choose a task", list(TASKS.keys()), horizontal=True)
user_text = st.text_area("Your text", height=200)

if st.button("Go"):
    if not user_text.strip():
        st.warning("Please type some text first.")
    else:
        try:
            client = Groq(api_key=api_key)
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {"role": "system", "content": TASKS[task]},
                        {"role": "user", "content": user_text},
                    ],
                )
            st.subheader("Answer")
            st.write(response.choices[0].message.content)
        except Exception:
            st.error(
                "Sorry, something went wrong while asking the AI. "
                "Please wait a moment and try again."
            )
